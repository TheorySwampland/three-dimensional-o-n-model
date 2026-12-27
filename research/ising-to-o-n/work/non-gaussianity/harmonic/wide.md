# 宽纪录上全部颜色的复场协方差

**研究推导，待复核。** 将[最后两轴](plane.md)的计算用于平方谱和可发散的磁核。主要输入为[按行和排序的实场定向](../frame/rowmass.md)。逐色加入外场时可将已经付过的误差当作算子扰动，新的同号四点切片仍有额外正幂。

## 结论

固定有限整数 $N\ge3$，零场铁磁单位球面。在所选观测窗口取确定正数乘自旋的实磁列 $Y$，零场单色协方差 $K$，$K v=v>0$，$\|v\|_2=1$。置
$$
  \eta^4=1-\mathbb E(v^\top Y^1)^4/3,\qquad
  \mu_i=v_i^2,\qquad k_{ij}=K_{ij}/(v_i v_j).
$$
只假定 $\eta\to0$ 且有固定 $\gamma<1$ 使
$$
          \sup_i\sum_{j\in T}\mu_j k_{ij}
                   \le C \mu(T)^{1-\gamma}\qquad\text{任意点集 }T.
                                                                    \tag{1}
$$
可设 $0<\gamma<1$。对 $p$ 取 $0\le p\le1$，将 $T$ 换成它的水平集再积分，用凹性即得同样的 $\sum_j\mu_j k_{ij}p_j\lesssim(\sum_j\mu_j p_j)^{1-\gamma}$。此条件还给 $\sup_i\sum_j\mu_j k_{ij}^r\lesssim_r1$，$1<r<1/\gamma$，在 $k_{ij}>\lambda$ 的集合上用一次 (1) 得到。

令 $A=K\otimes I_N$，$m(h),\Sigma(h)$ 为按 $e^{h^\top Y}$ 归一改权的均值和双线性协方差。则存在 $c,a>0$，使配分在下述复域非零，且
$$
  \boxed{\qquad
      \|m(h)-Ah\|_2+\|\Sigma(h)-A\|_{\rm HS}
                   \lesssim\eta^a
         \qquad(h_i\in\mathbb C^N,\ |h_i|\le c v_i/\eta).
     \qquad}                                                        \tag{2}
$$
常数只依赖 $N$ 及 (1) 的常数。对固定整数 $l\ge1$ 及任意 $|(F_b)_i|\le v_i$，特别有
$$
 \boxed{\quad
       \|\operatorname{cum}(Y,Y,F_1^\top Y,\ldots,F_l^\top Y)\|_{\rm HS}
                     \lesssim_l\eta^{l+a}.
      \quad}                                                        \tag{3}
$$
两个自由指标都在整盒，标记无需光滑，颜色随位置任意变化。(3) 是 (2) 沿各 $F_b$ 在半径 $c/(2l\eta)$ 的多圆周上取导数。

结论适用于有限图列及其固定窗口的热力学极限。三维最近邻模型在偶周期磁化率端点先取该温度的周期极限，假设 W 并沿 $3/2<\rho<2$ 的宽二荷纪录时，[主窗单位](../forecast/spaced.md#结论)满足 (1)，$\gamma=\rho/3$。

## 零场及小复域的准备

由[同号切片 (3)](../frame/rowmass.md#任意两枚标记与两个自由指标)，$B_u=S(\cdot,\cdot;u,u)$ 在零场对 $0\le u\le C v$ 有 $\|B_u\|_{\rm HS}\lesssim\eta^{2+b}$，其中 $b>0$。故[单腿的三次项及交错](../forecast/palette.md#单腿的三次项)给出均值、对数分支及该页 (4)，包括
$$
        |(\Sigma(h)x)_i|\lesssim v_i
            \qquad (|x_j|\le v_j,\ |h_j|\le c_1 v_j/\eta).
$$
这里单腿证明中使用磁核平方可积性的地方只在 $B_u$ 的界，已由同号切片代替。按[任意色的有界估计 (4)](../forecast/crossed.md#在原点附近用复锥场)，在同一区域有
$\|\Sigma(h)-A\|_{\rm HS}\lesssim1$，因 (1) 允许用任一 $1<r<1/\gamma$。可先把 $c_1$ 统一缩小。受 $C v$ 支配的四个实窗的累积量在此域中仍为 $O(\eta^4)$，用[各阶有号磁腿 (1)](../continuation/response/ising.md#单层与实场)在零场后的级数即可。

以下实场取 $|h_i|\le c_2 v_i/\eta$，$c_2$ 充分小。由上面逐点的协方差界，在大圆上对 $h$ 的公因子作 Cauchy，得到
$$
       |((\Sigma(h)-A)x)_i|\le C(c_2/c_1)v_i\qquad (|x_j|\le v_j).
$$
因此在已有实场之外仍有空轴时，令 $G$ 为该轴的二点，则
$Gv\asymp v$。给定其余分量后的符号图也保证 $G$ 逐项非负。

## 旧背景下的按行排序

设旧背景上还留有两根空轴，使用[最后两轴的初值](plane.md#最后两轴的初值)中 $G,S,B_u$ 的记号。暂设
$$
                        \|G-K\|_{\rm HS}\le e\le1.
$$
将证明
$$
       \|B_u\|_{\rm HS}^2\lesssim\eta^4
                \left(\eta^{(1-\gamma)/3}+e^{1/6}\right)
                   \qquad(v/2\le u\le2v).                           \tag{4}
$$
实际只需 $e$ 控制算子范数。把 $u$ 除以 $\sqrt{G(u,u)}\asymp1$ 得 $w$，令
$$
    h_i'=G(i,w),\quad \mu_i'=w_i h_i',\quad
        s_{ij}=B_w(i,j)/(h_i'h_j'),\quad m_i'=\sum_j\mu_j' s_{ij}.
$$
有 $h_i'\asymp v_i$，$\mu_i'\asymp\mu_i$，$0\le s_{ij}\le1$，$s\succeq0$，且
$$
       \sum_i\mu_i'm_i'=\Delta=1-\mathbb E_{\rm old}|z_w|^4/2
                      \lesssim\eta^4,\qquad m_i'\le\sqrt\Delta.
$$
此处 $z=(Y^1+\mathrm i Y^2)/\sqrt2$ 在这两根空轴上取值。

说明[实场定向 (1)](../frame/orient.md#结论)仍可使用。其余各色已有实场，故在[两列独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)中保留平面总荷平衡、系数非负和反演后的齐次实稳定性。沿 $2\sqrt t\,\Re z_w$ 加场，$\mathbb E_t z_f/\sqrt t=L_{p_f}(t w,w)$，由正负配平。沿 $p=t w$，该对数导数的实稳定多项式逼近为非负系数多项式之比，在上半平面虚部非正，极点只能在负实轴。故其分式为非负常数加若干正倍数的 $(1+ta)^{-1}$，$a>0$，常数项非负用 $t\ge0$ 上的取值。按原点值和一次导数应用 Jensen 再取极限，就得到所引文 (3)。同号标签撤场及 (4) 只用这些平面性质，其余步骤是对这两根实轴的真实概率计算。故原证在旧背景上不变。

按[行和较小的一侧](../frame/rowmass.md#只在较弱的一侧配窗)取
$$
       p_j=s_{ij}\mathbf1_{\{m_j'\le m_i'\}},\quad
        T=\sum_j\mu_j' p_j\le m_i',\qquad f_j=w_jp_j/T ,
$$
略去 $T=0$。有 $G(f,w)=1,\ d_{f|w}\le m_i'$。由 (1) 及 $\sum_j f_j^2\lesssim 1/T$ 得
$$
                   G(f,f)\le K(f,f)+e\|f\|_2^2
                                 \lesssim T^{-\gamma}+e/T.
$$
由实场定向及 $s$ 的 Cauchy，
$$
     \sum_{j:m_j'\le m_i'}\mu_j's_{ij}^2
          \lesssim T\big[(T^{-\gamma}+e/T)m_i'\big]^{1/6}
          \lesssim (m_i')^{1+(1-\gamma)/6}+e^{1/6}m_i'.
$$
两个方向合计覆盖全表，乘 $\mu_i'$ 后求和，以 $m_i'\le\sqrt\Delta$ 吸收额外幂，再恢复原单位即为 (4)。

## 不使用旧核的平方和

若 $e\lesssim\eta^\sigma$ 其中 $\sigma>0$，则 (4) 给出[最后两轴 (4)](plane.md#最后两轴的初值)的全部结论，允许缩小 $\sigma$。因此令 $p=s f/\eta,q=t g/\eta$，$v/2\le f,g\le2v$，$0\le s,t\le c_0$，可用[两列积分 (7)–(8)](plane.md#先沿正列积分)。在 $G_{ij}/(v_i v_j)\le\eta^{-1}$ 处，混合导数 $J=L_{pq}$ 与 $G$ 之差的平方和有额外正幂。余下集合记作 $T$。所引证明在 $T$ 上沿两个方向各作一次积分，给出
$$
       \sum_{(i,j)\in T}|(J-G)_{ij}|^2
          \lesssim\sum_{(i,j)\in T}G_{ij} a_i b_j+\eta^{2\sigma}
$$
其中 $a_i=v_i\sqrt{\widetilde q_i^*}$、$b_j=v_j\sqrt{q_j^*}$ 都非负，二范数一致有界。前面各步只用旧背景的 (4)、$Gv\lesssim v$、两列荷源的稳定性及四窗累积量。

上式只要 $\mathbf1_T G$ 有小算子范数。确实 $Gv\lesssim v$ 给每行 $T_i$ 的质量 $\mu(T_i)\lesssim\eta$。由 (1) 及对称性，按 $v$ 作 Schur 估计，
$$
        \|\mathbf1_T K\|_{\rm op}\lesssim\eta^{1-\gamma},
       \qquad
        \|\mathbf1_T (G-K)\|_{\rm op}\le\|G-K\|_{\rm HS}\le e .
$$
故 $J-G$ 的整张平方和有额外正幂。两份同号导数 $L_{pp},L_{qq}$ 则各由[一列单调性](plane.md#一列源的曲率变化)及 (4) 直接得到平方和的额外正幂。于是这两色的全部协方差块与零场初值的差在 Hilbert–Schmidt 范数中都有额外正幂。

## 从无场逐色加入

初始 $G=K$。先指定两根收尾色，其余 $N-2$ 根按任意次序加入真实窗 $t_a f^a/\eta$，$v/2\le f^a\le2v$，$|t_a|$ 有充分小的固定上界。每一步将待加的轴与任一根收尾色作上一节的平面。可先把实轴翻号后取两列相等，于是此步只在待加的轴上添真实场，所留轴的新协方差仍与 $K$ 相差一个幂小的 Hilbert–Schmidt 误差。归纳次数固定。

最后两根轴采用一般的独立正、负荷窗。因此在最后两色的每个协方差块上有一个固定实参数盒的幂估计。按[任意复场](plane.md#任意复场)的有限维插值，利用准备中给出的复域有界估计，可将这些参数恢复到原点邻域的任意复值。让任一对颜色作收尾色即可得到 (2)。这里对发散的 $K$ 本身没有取平方和。
