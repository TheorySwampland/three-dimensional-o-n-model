# 任意多出口的逐点条件与显式预测

取有限无向图上的零场铁磁 XY 模型，边权为
$\exp(J_{ij}\operatorname{Re}(z_i\bar z_j))$，$J_{ij}\ge0$，各点取单位圆 Haar 先验。将顶点分成保留侧 $D$ 和删除侧 $S$。$D$ 由互相无边的若干块 $D_j$ 组成，每块只接到 $S$ 上至多两个不同的点。允许不同块的出口相交，允许任意圈。令 $W_j=\sum_{i\in D_j}w_i z_i$，各块的系数实且同号，不同块可换号，$W=\sum_jW_j$。

以下给[共用出口的整体删除](port-star.md)之外的另一种充分条件。它逐点限制边与角响应，图可以有任意多个出口。证明给出一个只用每块本身计算的线性预测。以下为研究推导，待独立复核。

## 条件与结论

在 $S$ 上保留内部边，每个带两个出口 $s,t$ 的块再记为一条连接 $s,t$ 的边。允许重边。对每条这样的边 $e$ 定义角权 $L_e(x)$，$x=\operatorname{Re}(z_s\bar z_t)$。原有边取 $e^{J_{st}x}$，块边取固定 $z_s,z_t$ 后把块内自旋全部积分的配分函数，包括跨边，不包括 $S$ 内边。记
$$
 d_e^\pm=\left.\frac{d}{dx}\log L_e(x)\right|_{x=\pm1/2},\qquad
 c_e=\frac{d_e^-+d_e^+}4,\quad b_e=\frac{d_e^--d_e^+}4 .
$$
两系数非负，见下节。若有逐点正向量 $\varphi$ 满足
$$
 \boxed{\qquad
 (1+\sum_{e=st} b_e)\varphi_s
       \ge \sum_{e=st} c_e\varphi_t\qquad(s\in S),
 \qquad}                                                            \tag{1}
$$
其中每行对全部入射边求和，则
$$
       \boxed{\quad
        \min_{h\in\mathbb R^S}\mathbb E\left|W-\sum_s h_s z_s\right|^2
                      \le \mathbb E_D|W|^2 .
              \quad}                                                \tag{2}
$$
$\mathbb E_D$ 表示只留 $D$ 的自由期望。非负源可以将预测系数限制为非负。取 $\varphi_s=1$ 的充分条件为 $\sum_{e=st} d_e^+\le 2$ 于每个点，原有边在此和中贡献 $J_{st}$。

## 标签与根

用[双出口实稳定行列式](port-circle.md#一个两变量行列式)的有限逼近，暂省略逼近下标。给定 $S$ 上的自旋，$D_j$ 的条件均值记为 $m_j$，并记 $\Delta_j=m_j^2-\mathbb E(W_j^2\mid S)$。逼近时也用同一个记号。$S$ 上密度正比于一系列因子的乘积，每个因子为
$$
            L_a=1+a^2+2a\operatorname{Re}(z_s\bar z_t),
                          \qquad 0<a<1 .
$$
它来自一对互为倒数的负实根。每一对及下文每一个标签都按重数独立编号。单个因子对 $c_e,b_e$ 的贡献依次为
$$
    \frac{a(1+a^2)}{1+a^2+a^4},\qquad
    \frac{a^2}{1+a^2+a^4}.
$$
由固定旋角附近的一致解析逼近，求和的极限正是 (1) 中的两个数。下文记归一角平均为 $E$。

给每个 $L_a$ 设置一对标签 $\gamma,\gamma^*$，分别取端点次序 $(s,t)$ 与 $(t,s)$。记
$$
     f_\gamma=(\bar z_s+a\bar z_t)^{-1}=(z_s+a z_t)/L_a,
     \quad V_{\gamma v}=\mathbf1_{v=s}+a\mathbf1_{v=t},
     \qquad d_\gamma=E[\bar z_s\bar z_t f_\gamma^2].
$$
$d_\gamma$ 为实数，且与 $d_{\gamma^*}$ 相同。由[条件均值和二次读数](port-tangent.md#两种有理函数)，
$$
     \sum_j m_j = h^{(0)}\cdot z+\sum_\gamma p_\gamma f_\gamma,
     \qquad
     \sum_\gamma p_\gamma^2 d_\gamma\le \sum_j E|\Delta_j| .         \tag{3}
$$
这里 $p_\gamma$ 为实数，$p_\gamma p_{\gamma^*}\ge0$。原有边的标签取零。具体地，对块内非负源用所引行列式展开。两个极点的函数都是正系数乘上相应 $f_\gamma$，线性项也有非负系数。负源整块变号即可。对 $\Delta_j$ 乘 $\bar z_s\bar z_t$ 后，展开中两个不同指标的项约去角密度中相应的因子，留下非负的 Fourier 常数项；线性指标也一样。其余平方项正给出 (3) 的左侧。单出口的块只需线性项。

## 局部预测

令 $u=(1+a^2+a^4)^{-1}$，$v=a^3u$。对标签 $\gamma$ 取预测 $u z_s+v z_t$，残差 $g_\gamma$ 满足
$$
             L_a g_\gamma=-a(u z_s^2\bar z_t+v z_t^2\bar z_s).
                                                                    \tag{4}
$$
展开即可验证。因此
$$
 C_{\gamma i}=E[g_\gamma\bar z_i]\le0,\qquad
 R_{\gamma\lambda}=E[g_\gamma\overline{g_\lambda}]\ge0
                  \quad(\lambda\ne\gamma,\gamma^*).
                                                                    \tag{5}
$$
确实，读数和角密度的乘积可分别约去一枚和两枚不同的 $L_a$，剩余各因子有非负 Fourier 系数。$R_{\gamma\gamma}\ge0$ 当然成立。所有读数均为实数。

取标签权 $w_\gamma^*=\varphi_s+a\varphi_t$，并记
$$
  L_{\gamma i}=V_{\gamma i}E[\bar z_i^2 f_\gamma^2],\qquad
  H_{\gamma i}=u\mathbf1_{i=s}+v\mathbf1_{i=t},\qquad
  q_i=\varphi_i+\sum_{e=ij}(b_e\varphi_i-c_e\varphi_j)
$$
为当前有限逼近的量。分部积分给出
$$
      \sum_\lambda w_\lambda^* R_{\gamma\lambda}
       =\sum_i q_i C_{\gamma i}
                -\sum_i\varphi_i(L_{\gamma i}-H_{\gamma i}).
                                                                    \tag{6}
$$
事实上，对于 $D_i=\mathrm i^{-1}\partial_{\theta_i}$，设 $k_i$ 为在 $i$ 入射的根对数。由
$L_a=(z_s+a z_t)(z_t+a z_s)/(z_s z_t)$，角密度的对数在 $D_i$ 下的导数为
$-k_i+\sum_\lambda V_{\lambda i}z_i\overline{f_\lambda}$。
对 $\bar z_i g_\gamma$ 与角密度的乘积作 $D_i$ 积分得
$$
 \sum_\lambda V_{\lambda i}E[g_\gamma\overline{f_\lambda}]
          =(1+k_i)C_{\gamma i}-L_{\gamma i}+H_{\gamma i}.
$$
乘 $\varphi_i$ 后求和，并从 $f_\lambda$ 减去对应预测。每一对标签对 $\sum_\lambda w_\lambda^* H_{\lambda i}$ 的贡献为
$(1-b)\varphi_i+c\varphi_j$，其中 $b,c$ 为这一根对的两项贡献。这就给出 (6)。

## 同一对的余项

下面证明
$$
 \boxed{\quad
    L_{\gamma s}+d_\gamma-u\ge a n,\qquad
    L_{\gamma t}+a d_\gamma-v\ge n,\qquad
    n=(-R_{\gamma\gamma^*})_+ .
 \quad}                                                              \tag{7}
$$
去掉这一枚 $L_a$，以 $E_0$ 记剩余密度下的归一平均。令 $x=\cos\theta$，$\theta=\theta_s-\theta_t$，
$A=1+a^2,\ B=1-a^2,\ c=E_0 x,\ M=E_0 L_a=A+2ac$。有
$$
   0\le c\le1,\qquad
       a\le M d_\gamma\le a+Bc,\qquad
       M d_\gamma\ge a+B(1-a)c.                                      \tag{8}
$$
为证，记 $c_j=E_0\cos(j\theta)$。其序列 $1=c_0\ge c_1\ge c_2\ge\cdots\ge0$。确实，剩余密度仍为同型根对乘积。取 $s,t$ 的边缘后仍然如此，因为把每个一次因子看作实稳定线性式，抽取其余变量的指定次数保持实稳定；所得二变量齐次式的倒数根对给出上述形式。边缘的 Fourier 系数是对称单峰序列 $(b,1+b^2,b)$ 的卷积经归一化，仍对称单峰。最后一点可将各序列分解成非负的对称整数区间指示之和看出。现在
$$
     M d_\gamma=\frac{A-B^2 E_0(1/L_a)}{2a},\qquad
     B E_0(1/L_a)=1+2\sum_{j\ge1}(-a)^j c_j .
$$
后式在 $1-2ac$ 与 $1-2a(1-a)c$ 之间，得 (8)。

由 (4) 及 $E_0[(1+\cos(3\theta))/L_a]\ge(1+a)^{-2}$，
$$
   -M R_{\gamma\gamma^*}
     =a^2u^2 E_0\frac{-2a^3-(1+a^6)\cos(3\theta)}{L_a}
     \le a^2u^2\left(\frac{(1-a^3)^2}{B}-\frac{1+a^6}{(1+a)^2}\right)
     =:N .
                                                                    \tag{9}
$$
另一方面 $L_{\gamma s}=E[\bar z_s f_\gamma]-a d_\gamma$，
$L_{\gamma t}=E[\bar z_t f_\gamma]-d_\gamma$。因此 (7) 左边乘 $M$ 后由 (8) 分别下界为
$$
 \begin{aligned}
 p(c)&=1+ac+(1-a)[a+B(1-a)c]-u(A+2ac),\\
 t(c)&=a+c-(1-a)(a+Bc)-v(A+2ac).
 \end{aligned}
$$

具体有 $N\le 3a^2u^2/4$，$p(c)\ge 3a^3u^2/4$，$t(c)\ge3a^2u^2/4$。给出有理核算。后两式只需取 $c=0,1$。依次对
$$
   (1+a)^2(3-4N/(a^2u^2)),\qquad
   4p(c)/u^2-3a^3,\qquad 4t(c)/u^2-3a^2
$$
约去分母。对所得各多项式 $P$，取 $d=\deg P$，列出 $(1+r)^d P(r/(1+r))$ 的降幂系数。首式为
$$
       (20,12,3,20,30,16,3).
$$
后两式分别按 $p(0),t(0),p(1),t(1)$ 的顺序为
$$
 \begin{aligned}
 &(9,63,169,303,391,373,255,117,32,4,0),\\
 &(9,24,40,36,22,12,8,4,1,0,0),\\
 &(21,117,260,340,350,470,748,940,817,477,180,40,4),\\
 &(21,165,572,1220,1758,1798,1312,668,225,45,4,0).
 \end{aligned}
$$
全都非负，取 $r=a/(1-a)$，结合 (9) 即得 (7)。

## 合并标签

若当前逼近有 $q_i\ge0$，由 (5)–(7) 得
$$
      \sum_\lambda w_\lambda^*(R_{\gamma\lambda})_+
               \le w_\gamma^* d_\gamma .
$$
唯一可能的负项在 $\gamma^*$，去掉时至多增加 $(a\varphi_s+\varphi_t)n$。若 (1) 只在极限成立，右边可换为 $(1+o(1)) w_\gamma^* d_\gamma$。事实上由 (4) 约去分母，
$|C_{\gamma i}|\le a(u+v)/M\le 2d_\gamma$，而图与 $\varphi$ 固定，所有 $q_i$ 的负部一致趋零。

因为 $p_\gamma p_{\gamma^*}\ge0$，只去掉 $R$ 的负项得到二次型上界。再对每个正项用
$2p_\gamma p_\lambda\le p_\gamma^2 w_\lambda^*/w_\gamma^*
 +p_\lambda^2 w_\gamma^*/w_\lambda^*$，由对称性得到
$$
        E\left|\sum_\gamma p_\gamma g_\gamma\right|^2
           \le (1+o(1))\sum_\gamma p_\gamma^2 d_\gamma
           \le (1+o(1))\sum_j E|\Delta_j| .
$$

利用
$$
 u+v=(1+a)/(1+a+a^2),\qquad u-v=(1-a)/(1-a+a^2)
$$
可把预测写回原图。对 $D_j$ 的两出口取 $z_s=e^{\mathrm i\theta/2},z_t=e^{-\mathrm i\theta/2}$，记相应条件均值为 $M_j(\theta)$。由 (3) 中各函数直接算得，块预测 $\alpha_j z_s+\beta_j z_t$ 满足
$$
       \alpha_j+\beta_j=\frac{\operatorname{Re}M_j(\pi/3)}
                               {\cos(\pi/6)},\qquad
       \alpha_j-\beta_j=\frac{\operatorname{Im}M_j(2\pi/3)}
                               {\sin(\pi/3)}.                         \tag{10}
$$
线性项也满足 (10)。单出口时直接取条件均值。故预测系数和条件矩随逼近收敛。若 $W_j$ 非负系数，$\alpha_j,\beta_j$ 非负。回到真模型，给定 $S$ 后各块独立，逐块的[条件方差加二阶读数上界](port-circle.md#归结为角度上的线性预测)再相加，得到 (2)。具体地，(2) 中的最优预测可换成 (10) 与单出口预测之和。

本页仍要求每个保留块只经至多两个点接入。取统一 $\varphi$ 时，只要每个点入射的 $d_e^+$ 之和受控，即使有任意多个出口共存也可用 (2)。另一方面，仅有两个出口时无需 (1)，可直接使用[齐向预测](port-tangent.md)。
