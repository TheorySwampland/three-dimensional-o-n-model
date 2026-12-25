# 在走完场路的余图上，固定一个端点窗后的一访行

**研究推导，待复核。** 用[临界设定与量词](../weight/README.md#临界设定与量词)，$N=3,4$，W 及可积二荷纪录。沿[联合极限](../report/recover.md#所用的联合极限)，记 $G$ 为磁核，$K$ 为二荷核。取固定宏观开立方体 $D$，$X^j_i=\sqrt2 s_i^j$，$Z_i=(X^1_i+\mathrm i X^2_i)/\sqrt2$。以下磁窗 $h$ 放在格点时指
$$
       h_{[R]}(i)=h(i/R)/(R^3\sqrt{g_R}).
$$
单色二点型写成 $V_a(f,h)$，其中 $a$ 是实际剩余平方半径表，初图用下标 $0$。有时直接在型或磁读数中使用格点权。主窗 $F_R$ 是 $D$ 上初图单色二点的正主特征向量，取 $V_0(F_R,F_R)=1$。按[主窗收敛](../weight/apply.md#主窗的收敛)，去掉采样单位后它在 $L^2$ 收敛到 $F$，$G(F,F)=1$。且在格盒上
$$
                  c\le R^3\sqrt{g_R}F_R(i)\le C .
$$
上界用[二点平方尾](../space/read.md)和特征方程逐行 Cauchy，下界用盒内核的统一正下界及主窗的 $L^1$ 收敛。核的下界可由轴向比较到固定倍数的 $R$ 后用正 Yukawa 极限得到。

取 $d=1-\langle(X^1_{F_R})^4\rangle_0/3$，$\tau=\sqrt d$，$t=\sqrt{s/\tau}$。把 $e^{tX^1_{F_R}}$ 展开读完全部指定场路，按[场路律](../hidden/flow.md#结论)归一，记作 $\mathcal B_s$，余表 $a$ 上用零场。$s$ 可在任一固定正紧区间内任取。以下概率都对 $\mathcal B_s$。置
$$
  v_i=\frac{w(i/R)}{R^3 b_R},\quad Q=\sum_i v_i Z_i^2,\quad K_a(w)=\langle |Q|^2\rangle_a,\quad
  L(\gamma)=\sum_i v_i T_i^\gamma .
$$
$w\in C_c^\infty(D)$ 非负。按[普通链的绝对时间](../../traceaxis/active.md#普通链的绝对时间)，$\mu^a_{fh}$ 为一条新的指定普通桥测度，质量 $V_a(f,h)$，带号端窗作线性延拓。写
$$
 B_a(f,h)=\int L\,d\mu^a_{fh}
          =\tfrac12\langle Q\bar Z_f\bar Z_h\rangle_a,\qquad
 l_a(f)=\int L^2\,d\mu^a_{ff}.
$$

## 结论

固定非负连续窗 $f$ 于 $\bar D$，盒外取零。令 $p=\alpha w Gf$，$(Gf)(x)=\int_D G(x-y)f(y)\,dy$。则对任意固定 $C$，
$$
 \boxed{\quad
    |l_a(f)/2-G(p,p)|
       +\sup_{|h|\le C F_R}|B_a(f,h)-V_a(p,h)|
                         \ \longrightarrow 0\quad\text{依概率} .\quad}    \tag{1}
$$
这里 $h$ 是任意格点权，选取时可以看到完整余表。也允许固定端取主窗 $F_R$，此时用 $F$ 定义 $p$。若 $f=0$ 无须证明。

## 读一条新桥的平均值

先在初图上有
$$
 B_0(f,h)\to G(p,h),\qquad l_0(f)\to 2G(p,p)                     \tag{2}
$$
对固定两窗成立。第一式由[磁链](../../tensor/apply.md#结论)和[联合矩](../report/recover.md#所用的联合极限)。第二式可在初图沿 $X^1_f$ 加固定场 $u$。用[场腿接法 (2)](../../larger/pair.md#有限图上按磁端接法分开)，
$$
   \langle |Q|^2\rangle_u-\langle Q^2\rangle_u
       -\langle |Q_\perp|^2\rangle_u =u^2 l^u_0(f).
$$
$Q_\perp$ 改用两根空轴，$l^u$ 的普通桥只在扣除时间后的配分保留外场。对 $u=1$，左边按联合极限收敛到 $2G(p,p)$，因为第一根高斯轴平移 $Gf$，虚部因此增加 $\alpha X^2(wGf)$，横向不变。固定场下可用零场的磁指数矩与张量高矩截尾。由[双访稳定 (1)](../../larger/pair.md#结论)得 $l^1_0(f)-l_0(f)\to0$，应用时先将磁窗归一。连续窗及格盒边界的逼近与主窗一样按磁 $L^2$ 误差处理。

记 $U=F_R$。对新的指定桥先给定旧场路或先读新桥，两种次序由配分比消去给出
$$
 \mathbb E_{\mathcal B_s}\mu^a_{fh}(d\gamma)
    =R_t(\gamma)\mu^0_{fh}(d\gamma),\qquad
 R_t=\frac{\langle\exp(tX^1_U)\rangle_{\mathbf 1-T^\gamma}}
            {\langle\exp(tX^1_U)\rangle_0}.
$$
由[两实场亲和度 (2)](../../plateau/affinity.md#两个实场)，
$\int(\sqrt{R_t}-1)^2\,d\mu^0_{UU}=O(\tau)$。另有
$$
        \int L^4\,d\mu^0_{UU}
                   \le\langle (X^1_U)^2(\Re Q)^4\rangle_0=O(1).
$$
确实按[独立染色](../../larger/divide.md#一访趋零时二荷的方向不变)只指定两枚第一色端。给定这条路后，$\Re Q$ 等于余图同一读数加 $L$。这也可将两色平方写成各色占用的和，对闭圈和指定路用同一实际时间分配，指定路全属第一色。余图由交换两轴使奇矩为零，保留四次项即得不等式。

于是 $\int L^2(1-R_t)_+\,d\mu^0_{UU}=o(1)$。另一方面，
$\int L^2 R_t\,d\mu^0_{UU}=l^t_0(U)$，按[极点尺度双访上界](../weight/pole.md#再用横场得到方差的正确常数)及[系数 (3)](../weight/apply.md#系数及实际观测)，上极限至多为 (2) 中主窗的极限。因而
$$
          \int (1+L^2)|R_t-1|\,d\mu^0_{UU}\to0.
$$
常数项直接用亲和度。对初图桥测度逐条用 $|f|,|h|\le C U$ 支配，可将 (2) 左边都换成余图后的平均值。特别 $\mathbb E l_a(U)$ 有界。

## 一条二次型不等式

由[强场余图](../hidden/flow.md#结论)及[余图协方差 (1)](../hidden/cov.md#逐项取绝对值的二阶估计)，依概率有
$$
 V_a(U,U)\to1,\quad d_a=V_a(U,U)^2-\langle(X^1_U)^4\rangle_a/3\to0,
 \quad V_a(g,h)\to G(g,h)
$$
对固定窗成立，二点还在均方下收敛。另 $\mathbb E K_a(w)\le K_0(w)=O(1)$，因在与场正交的两轴读数可直接将全部场路求回，再用[两块反序 (2)](../weight/pole.md#与纵向场正交的两根轴)。以下先沿任意确定余表列使上述收敛成立于所需固定窗，$K_a(w),l_a(U)$ 有界。

对任意 $|h|\le C U$，有
$$
          B_a(f,h)^2\le \tfrac12 l_a(f) V_a(h,h)+o(1).            \tag{3}
$$
为证，沿余图 $X^1_f$ 加**固定**实场 $u>0$。令 $D_1=\sum v_i X^1_i X^2_i$，则由[两次读数 (3)](../../armmass/extension.md#一条带场桥的两次读数)或直接按三根轴接场，
$$
 \langle D_1 X^2_h\rangle_{a,u}=u B_a^u(f,h),\quad
 \langle D_1^2\rangle_{a,u}=\tfrac12 K_a^u(w)+\tfrac12 u^2 l_a^u(f)
$$
其中 $K_a^u$ 用空轴。这两式只用三根轴。由两块反序 $K_a^u\le K_a$。所有 $[0,C'U]$ 内的磁窗在此确定余图上都有趋零的未归一四阶亏损，且任意有限组的矩沿协方差收敛子列满足 Wick，见[指定配对 (1)](../../arrival/linear.md#结论)。故
$\langle(X^2_h)^2\rangle_{a,u}=V_a(h,h)+o_u(1)$，用次高斯界传固定指数。双访稳定又给 $l_a^u(f)=l_a(f)+o_u(1)$。

还有 $B_a^u(f,h)=B_a(f,h)+o_u(1)$。将 $h$ 拆为正负部，对非负部 $k$ 用[一访行 (1)](../../larger/line.md#结论)于 $f,f+k,f+2k$ 再取线性组合。这三窗的方差都在正紧区间内，故可先归一，且该引理误差所乘的一访总量由 $B_a(U,U)\le\sqrt{l_a(U)V_a(U,U)}$ 上控。现在用 Cauchy，先送图列，再令 $u\to\infty$，得到 (3)。这对任意选择的 $h$ 成立，故正误差的上确界也趋零。由有界性条件的紧性，回到随机余表时该上确界依概率趋零。

## 取等并移动第二个端点

设 $A=l_a(f)/2$，$B=B_a(f,p)$，$C'=V_a(p,p)$。由 (3)，
$$
             A-2B+C'\ge -o_{\Pr}(1).
$$
三项期望都趋于 $G(p,p)$。负部一致可积，因为 $|B|\lesssim\sqrt{l_a(U)V_a(U,U)}$，前一因子开方前一阶矩有界，后一因子开方前二阶矩有界。因此整个差依概率趋零。再由 (3) 有 $(\sqrt A-\sqrt{C'})^2\to0$ 依概率，得 (1) 第一项。在同一差式中将 $p$ 替换为 $p\pm r h$，$r>0$ 固定，两边的差式均有同样的统一下界。相减估计线性项，得
$$
   \sup_{|h|\le C U}|B_a(f,h)-V_a(p,h)|
       \le o_{\Pr}(1)/r +r C^2 V_a(U,U)/2 .
$$
先取极限再送 $r\downarrow0$，得 (1)。
