# 任意秩的真实临界谱顶也有四轴重采的一致谱隙

**研究推导，待复核。** 接[严格谱顶下的比较](margin.md)及[投影表的 Fisher 信息](gram.md)。用辅助场上的分方向 Bochner 公式。标量曲率可以退化，主要利用同一位置的各颜色方向退化程度一致。

## 结论

固定 $N\ge5$，任意有限单位球面图，作用为
$$
             \tfrac12\sum_{ij} J_{ij}s_i\cdot s_j+\sum_i b_i\cdot s_i .
$$
外场 $b_i$ 可任意。允许任意补对角，非对角元也不要求同号。若有一种补法和逐点数 $\delta_i\ge0$ 使
$$
                   0\preceq J\preceq N\operatorname{diag}(1+\delta_i),
                                                                    \tag{1}
$$
则任一平方可积读数 $F$ 满足
$$
   \boxed{\qquad
       \operatorname{Var} F
          \le C_N\exp\!\left(C_N\sum_i\delta_i^2\right)
                   \int\|(I-K_W)F\|_2^2\,dW .
       \qquad}                                                     \tag{2}
$$
$W$ 为 Haar 四维子空间，$K_W$ 为给定全部自旋在 $W^\perp$ 的投影后作条件期望。零场时可照[共同转动](margin.md#高斯辅助场)改用固定目标平面加任意两根互补坐标轴的有限组 $W$。

特别只须 $0\preceq J\preceq NI$ 即有一致余量，不带谱顶距离的损失，也无[低秩比较](gram.md)对秩的限制。若某族图可使 $\sum_i\delta_i^2=o(\log n)$，费用就为 $n^{o(1)}$。这与[任意小固定超额下仍能失去一致隙](observer.md#结论)相容。三维原温最近邻尚未由 (1) 取得所需小费用。

## 助场势的曲率

取 $J=VV^{\mathsf T}$，行向量记为 $v_i^{\mathsf T}$，列数为 $r$。令 $H$ 为 $r\times N$ 标准高斯阵。联合律相对高斯与独立均匀球面先验乘
$$
       \exp\sum_i u_i\cdot s_i,\qquad u_i=H^{\mathsf T}v_i+b_i .
$$
积分高斯恰给原图。给定 $H$ 后各点带真实实场 $u_i$ 独立。记
$$
       t_i=|u_i|^2,\qquad L(t)=\log\Phi_N(\sqrt t),\quad
       g(t)=2L'(t),\qquad \beta(t)=1/N-g(t).
$$
按[单球面估计 (4)](gram.md#高斯场与可见投影)，
$$
       \beta(t)\asymp_N\min(t,1),\quad
       0<g(t)\le C_N(1+t)^{-1/2},\qquad
       0\le-t g'(t)\le C_N\beta(t).
                                                                    \tag{3}
$$
确实 $g(0)=1/N$ 且 $-g'\asymp(1+t)^{-3/2}$，无穷远处 $g$ 的上界也可直接用单轴均值不超过一。

先看 $\delta_i=0$。辅助场的负对数边缘势为
$$
                       \mathcal V(H)=\tfrac12\|H\|^2-\sum_i L(t_i).
$$
对任一 $r\times N$ 方向 $B$ 有
$$
 \begin{aligned}
       \mathcal H_H(B):=\partial_B^2\mathcal V
        &=\|B\|^2-\sum_i|B^{\mathsf T}v_i|^2/N\\
        &\quad+\sum_i
             \left(\beta(t_i)|B^{\mathsf T}v_i|^2
                    -2 g'(t_i)(u_i\cdot B^{\mathsf T}v_i)^2\right).
 \end{aligned}
$$
由 (1) 和 (3)，去掉最后一项后的二次式 $\mathcal A_H(B)$ 非负，且
$$
          \mathcal A_H(B)\le\mathcal H_H(B)\le C_N\mathcal A_H(B),
         \qquad
          \mathcal A_H(B\Pi_W)\le\mathcal A_H(B).
                                                                    \tag{4}
$$
第二个比较因为 $\mathcal A_H$ 以同一实对称阵分别作用于每一列。特别即使曲率有零方向，也有
$\mathcal H_H(B\Pi_W)\le C_N\mathcal H_H(B)$。

## 只改变隐藏颜色的似然

固定 $W$，令 $z_i=\Pi_{W^\perp}s_i,\ y_i=1-|z_i|^2$。给定 $H$ 后，各点独立，$z_i$ 的密度相对均匀球面的相应投影是
$$
          \exp\{u_i\cdot z_i+L_4(y_i|\Pi_Wu_i|^2)-L(t_i)\},
              \qquad L_4(t)=\log\Phi_4(\sqrt t).
$$
对 $B=B\Pi_W$，密度对数的导数为
$$
        (u_i\cdot B^{\mathsf T}v_i)
                         [2y_i L_4'(y_i|\Pi_Wu_i|^2)-g(t_i)] .
$$
绝对值至多 $C_N\min(1,|u_i|)|B^{\mathsf T}v_i|$。这是因为 $2L_4'(t)$ 和 $g(t)$ 都至多为 $C_N/(1+\sqrt t)$。各点得分均值为零，给定 $H$ 后将其方差相加，利用 (3)、(4)，得整表得分的平方均值满足
$$
             I_H^W(B)\le C_N\sum_i\beta(t_i)|B^{\mathsf T}v_i|^2
                                     \le C_N\mathcal H_H(B).
                                                                    \tag{5}
$$
这里没有改变已经读出的场分量，故无需对其线性得分取得同样的退化。

## 用分颜色算子作对偶

记 $\partial_W$ 为把梯度投到右乘 $\Pi_W$ 的子空间。辅助场的负生成元和局部版本是
$$
  \mathscr L=-\Delta+\nabla\mathcal V\cdot\nabla,\qquad
  \mathscr L_W=-\Delta_W+\partial_W\mathcal V\cdot\partial_W .
$$
因 $E_W\Pi_W=(4/N)I$，$\mathscr L=(N/4)\int\mathscr L_W\,dW$。对紧支撑光滑 $\psi$，逐列分部给
$$
 \begin{aligned}
   \|\mathscr L\psi\|_2^2
       &=E\big[\|\nabla^2\psi\|_{\rm HS}^2+\mathcal H_H(\nabla\psi)\big],\\
   \|\mathscr L_W\psi\|_2^2
       &=E\big[\|\partial_W^2\psi\|_{\rm HS}^2+
                                   \mathcal H_H(\partial_W\psi)\big]
                             \le C_N\|\mathscr L\psi\|_2^2 .
 \end{aligned}                                                      \tag{6}
$$
这里仅对辅助场期望。两式都是将生成元的一份导数分部，另一份导数穿过生成元时留下势的 Hessian。局部式可先固定其余列再分部。末个不等式用 (4)。

先设 $F$ 有界，令
$$
       f(H)=E[F\mid H],\qquad g_W(z)=E[F\mid z],\qquad
                     f_W(H)=E[g_W(z)\mid H].
$$
对 $g_W$ 作似然微分，(5) 给
$$
       |\nabla f_W\cdot B|^2\le
           C_N\operatorname{Var}(g_W(z)\mid H)\mathcal H_H(B)
                                   \qquad(B=B\Pi_W).
$$
因此
$$
 \begin{aligned}
    |\langle f,\mathscr L_W\psi\rangle|
       &\le \|f-f_W\|_2\,\|\mathscr L_W\psi\|_2+
                   |E[\partial_W f_W\cdot\partial_W\psi]|\\
       &\le C_N\big(\|F-g_W\|_2^2+E\operatorname{Var}(F\mid H)\big)^{1/2}
                                                    \|\mathscr L\psi\|_2 .
 \end{aligned}                                                      \tag{7}
$$
末步还用了 $\|f-f_W\|_2\le\|F-g_W\|_2$ 和
$E\operatorname{Var}(g_W\mid H)\le2\|F-g_W\|_2^2+2E\operatorname{Var}(F\mid H)$。

$\mathscr L$ 在这些 $\psi$ 上的像稠密于中心化空间。若 $q$ 与像正交，则 $\operatorname{div}(e^{-\mathcal V}\nabla q)=0$ 分布成立，局部椭圆正则性给局部弱解。用 $q$ 乘半径 $R$ 的截断平方作测试，得 $E[\mathbf1_{\{\|H\|<R\}}|\nabla q|^2]\le C R^{-2}E q^2$，故 $q$ 常数。于是平均 (7) 后得到
$$
      \operatorname{Var} f(H)
       \le C_N\left(\int\|F-g_W\|_2^2\,dW+E\operatorname{Var}(F\mid H)\right).
$$
最后一项在给定 $H$ 后由[任意实场的乘积比较](margin.md#同一个平面同时用于所有点)控制，再忘去所给的 $H$ 只会增大条件方差。合并全方差和平方可积逼近，证得 (2) 的零超额版本。

## 允许逐点越界

现在取一般 (1)。记 $a_i=1/[N(1+\delta_i)]$。由 (1) 有 $V^{\mathsf T}\operatorname{diag}(a_i)V\preceq I$。只改辅助场的边缘，保留给定 $H$ 的自旋核原封不动。把势中各 $L(t_i)$ 换成 $\bar L_i(t_i)$，其中
$$
      2\bar L_i'(t)=\bar g_i(t)=
               \min\left\{g(t),\frac{a_i}{2}(1+N g(t))\right\},
                 \qquad \bar L_i(0)=0 .
$$
先核对密度变化，
$$
                     0\le L(t)-\bar L_i(t)\le C_N\delta_i^2 .
                                                                    \tag{8}
$$
若 $\delta_i\le1$，两支不同只在
$g(t)>1/[N(1+2\delta_i)]$，由 (3) 及严格下降知此区间长度至多 $C_N\delta_i$，两支差至多 $1/N-a_i\le C_N\delta_i$。若 $\delta_i\ge1$，同一门槛给 $t\le C_N(1+\delta_i)^2$，将 $g(t)\le C_N/\sqrt t$ 积分即得 (8)。

将 (4) 的首行二次式中 $1/N$ 改为 $a_i$，$\beta(t)$ 改为 $\bar\beta_i(t)=a_i-\bar g_i(t)$。有
$$
       \bar\beta_i(t)\ge (Na_i/2)\beta(t),\qquad
               -t\bar g_i'(t)\le C_N\bar\beta_i(t).
$$
第二式在第二支时由 (3)。在第一支且 $\delta_i\le1$ 时也由 (3)；若 $\delta_i\ge1$ 且取第一支，则 $g(t)\le a_i/(2-Na_i)\le 2a_i/3$，故用 $-t g'(t)\le C_N g(t)$ 即可，后者由[单球面曲率及大场均值](gram.md#高斯场与可见投影)得到。于是 (4)、(6) 原样成立。(5) 仍然用真实核求导，因此常数至多多乘 $2(1+\max_i\delta_i)$。

改后的势有局部 Lipschitz 的一阶导，二阶式按几乎处处 Hessian 分部即可，像稠密性证明也不变。若希望全用光滑势，可在每个小区间上平滑取极限，或在分部前对势作普通卷积，紧支撑上二阶导的积分收敛。故 (7) 至最后的方差比较对修改后的联合律成立，多出的系数至多 $C_N(1+\max_i\delta_i)$。此时 $g_W$ 按修改后的自旋边缘取条件均值。

由 (8)，两份联合律的双向密度比都至多 $\exp(C_N\sum_i\delta_i^2)$。方差是对所有常数的均方误差下确界，一份重采能量是对全部给定投影读数的均方误差下确界。所以转回原自旋边缘各付一次密度比，吸收前面的线性系数，即有 (2)。
