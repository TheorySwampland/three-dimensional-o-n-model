# 强场旧桥以后，任一预定子窗的二点误差与首窗同阶

**研究推导，待复核。** 在[余图的典型亏损](remainder.md)中取固定有限整数 $N\ge3$。初图的实磁窗 $U\ge0$ 方差一，亏损 $d=\tau^2$。旧桥律取 $\nu=\mathcal B(L)$，$L\tau\le A_0$，不要求平移不变。用 $V_a(g,h)$ 表余图上含实际半径的任一单色二点，$V_0$ 为初图，仍记 $V_a=V_a(U,U)$、$d_a=V_a^2-\langle X_U^4\rangle_a/3$。结论允许子窗是随图变化的任意格点表。

## 结论

对任一 $0<\delta\le1$，有一个不依赖子窗的旧桥事件 $E$，使
$$
 \boxed{\begin{aligned}
    \nu(E^c)&\le C\delta ,\\
    \mathbb E_\nu\big[\mathbf1_E
       (|V_a(g,h)-V_0(g,h)|^2+d_a)\big]&\le C d/\delta
                                   \quad (|g|,|h|\le U).
 \end{aligned}}                                                     \tag{1}
$$
子窗先定，$\sup$ 在期望外。与[强场整张协方差](../continuation/hidden/cov.md#逐项取绝对值的二阶估计)相比，这里去掉低概率事件，处理任意固定有限分量，保留带号分离窗的平方误差，不主张任意四下标的逐项绝对值。典型误差为 $O_{\Pr}(\tau)$。常数允许依赖 $A_0$。

记 $P_a^g(x)=\langle\exp(\sqrt{2x}X_g)\rangle_a$。对 $0\le g\le U$，若在旧桥记录上再乘 $P_a^g(x)$ 归一得 $\rho_g$，则
$$
       \boxed{\qquad
           \|\rho_g-\nu\|_{\rm TV}\le C (x\tau)^{2/3},
                 \qquad 0\le x\tau\le1 .
       \qquad}                                                      \tag{2}
$$
所以在旧桥以后可以用与旧窗不同的一个子窗增加小比例的场强平方。新场由与旧场正交的一根轴承接。这里比较的是只保留旧桥的边缘律。

## 两根磁轴的扇区

固定一张图，令 $g$ 为任一实窗，$|g|\le U$。$X,Y,Z$ 是三根实轴，都带 $\sqrt2$。定义整函数
$$
     F(y,z)=e^{-yV(U,U)-zV(g,g)}
           \left\langle e^{\sqrt{2y}X_U+\sqrt{2z}Y_g}\right\rangle .
$$
本节不要求 $V(U,U)=1$，写 $D=V(U,U)^2-\langle X_U^4\rangle/3$。对 $n=i+j\ge2$，
$$
       |[y^i z^j]F|\le (C\sqrt D/\sqrt n)^n,\qquad
                  [y]F=[z]F=0 .                                    \tag{3}
$$
证明把[小角扇区](../blocktilt/pole.md#小势和根的扇区)用于各点角度不同的实磁源。在直线 $z=r y$，$0\le r\le1/16$ 上，方向为 $A=X_U+\sqrt r\,Y_g$。由[球面锥无零性](../../continuity/cone-source.md#实铁磁图)，$\langle e^{tA}\rangle$ 在 $|\Re t|>|\Im t|/4$ 无零。零权点可补小正数再用 Hurwitz。由 [D’Ambrosio 定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1) 的逐点锥条件也可直接得到，单一同向窗的纯虚零点结论没有覆盖此直线。

关于 $y$ 取亏格零的 Hadamard 分解，
$$
      F(y,ry)=\prod_j(1+c_j y)e^{-c_j y},
                       \qquad |\arg c_j|\le2\arctan(1/4).
$$
$A$ 有界、零场对称，未扣二次项时关于 $y$ 的阶至多 $1/2$。由扇区和四阶系数，
$$
   \cos(4\arctan(1/4))\sum_j|c_j|^2
         \le \sum_j c_j^2= -\operatorname{cum}_4(A)/3\le C D .
$$
末步由[指定配对 (1)](../arrival/linear.md#结论)，将 $g$ 拆正负、逐根用 $U$ 支配，每个颜色表的三份配对误差都是 $O(D)$。初始方差不为一时按 $V(U,U)$ 重标再乘回，方差零时有效支撑为空。用 $|(1+w)e^{-w}|\le e^{|w|^2/2}$，在半径 $\sqrt{n/D}$ 上用 Cauchy 得 $[y^n]F(y,ry)$ 满足 (3) 的界。这个系数是 $r$ 的次数至多 $n$ 的多项式。在 $[0,1/16]$ 取 $n+1$ 个等距节点插值，$|r|\le1$ 上的放大至多 $(32n)^n 2^n/n!\le C^n$。再用 Cauchy 得 (3)。

沿 $X_U$ 加场 $\sqrt{2y}$，$\langle\cdot\rangle_y$ 表归一期望。令 $H=V(g,g)$。对 $y\sqrt D\le A_1$，有
$$
 \begin{aligned}
      |\langle Y_g^2\rangle_y-H|&\lesssim_{A_1} yD,\\
      |\langle Y_g^4\rangle_y/3-2H\langle Y_g^2\rangle_y+H^2|
                                      &\lesssim_{A_1} D .
 \end{aligned}                                                      \tag{4}
$$
两项分别用 $F(y,z)/F(y,0)$ 在 $z=0$ 的一、二次导数，分母由单窗乘积满足 $F(y,0)\ge e^{-y^2D/2}$。分子用 (3) 求和，第一式的次数至少二，因而多保留一个 $y$。

## 同窗余场下的子窗亏损

在初图取 $x=\delta/\tau$，$A=L+x$，按[正余场 (3)](remainder.md#正余场的比较)取已读记录的倾斜律 $\rho$，密度对 $\nu$ 正比于 $P_a^U(x)$。先取 $0\le g\le U$。在当前余图上用 $\langle\cdot\rangle_{a,x}$ 表保留场 $\sqrt{2x}X_U$ 的期望，记
$$
       H=V_0(g,g),\quad H_a(x)=\langle Y_g^2\rangle_{a,x},\quad
       D_a(g;x)=H_a(x)^2-\langle Y_g^4\rangle_{a,x}/3 .
$$
有逐图比较
$$
                0\le D_a(g;x)\le D_a(U;x)=B_a(x).                  \tag{5}
$$
末式由转动 $X,Y$ 得到，给 $Y_U$ 增场 $r$ 的配分比恰为 $P_a^U(x+r^2/2)/P_a^U(x)$。前两项只用剩余的两个空轴 $Y,Z$。具体地，在该平面取 $\zeta=(Y+\mathrm i Z)/\sqrt2$，设 $T(b,c;p,q)$ 为
$$
 \tfrac12\left[V(b,p)V(c,q)+V(b,q)V(c,p)
                    -\langle\zeta_b\zeta_c\bar\zeta_p\bar\zeta_q\rangle_{a,x}\right]
$$
其中 $V$ 是此场下的 $Y$ 轴二点。对 $p=q\ge0$，$T(b,c;p,p)$ 在 $b,c\ge0$ 时非负。确实给负荷加固定源 $\bar\zeta_p$ 后，在正荷源零点取对数混合导数，恰得到 $-T$，非正性由[固定负源的实稳定性](../../continuity/cone-source.md#平面荷的逼近系数)及 Rayleigh 不等式，另见[同号标号的比较](../continuation/weight/middle.md#纵向方差)。实场 $X_U$ 正交于该平面，保留稳定性。由翻转 $Z$ 得两对互换对称，故将 $T(g,g;g,g)$ 先在第一对再在第二对展开增至 $T(U,U;U,U)$ 只增不减。平面转动使对角值正是 $D_a(g;x)$。

对任意固定 $Y$ 轴多项式 $P$，
$$
      \mathbb E_\rho\langle P\rangle_{a,x}=\langle P\rangle_{0,A} .
$$
这是将 $X$ 轴磁源展开并先读时刻不超过 $L$ 的桥，未读 $X$ 端仍不能接 $Y$。由 (5)、[余场二次变差](remainder.md#正余场的比较)及 (4)，
$$
 \begin{aligned}
    \mathbb E_\rho |H_a(x)-H|^2
     &=\mathbb E_\rho D_a(g;x)
            +\langle Y_g^4\rangle_{0,A}/3
              -2H\langle Y_g^2\rangle_{0,A}+H^2\\
     &\le 2Ad/x+O(d)\lesssim d/\delta .
 \end{aligned}
$$
取[撤场时的事件](remainder.md#正余场的比较)
$E=\{x^2B_a(x)\le1/4,\ |x(C_a(x)-1)|\le1\}$。在 $E$ 上 $d\nu/d\rho\le e$、$d_a\le4 B_a(x)$、$x\sqrt{d_a}\le1$。于是 (4) 在这张余图上以 $y=x$ 使用，给
$$
       |H_a(x)-V_a(g,g)|^2\lesssim x^2d_a^2\le d_a .
$$
将两份误差合并，便得 (1) 的同窗结论。将 $g,h$ 分正负，再用 $g,h,(g+h)/2$ 极化，得到全部 (1)。

## 变更额外场的窗

回到 $\nu$ 与 $0\le g\le U$。这里 $x$ 可另取，$b=x\tau\in(0,1]$。令 $F$ 取初图。展开正交轴，
$$
       \mathbb E_\nu P_a^g(x)=e^{xH}\frac{F(L,x)}{F(L,0)} .
$$
由 (3) 对 $z$ 的系数求和，得右侧比值为 $1+O(b)$，所以小 $b$ 时
$$
       \log\frac{d\rho_g}{d\nu}
              \ge x(V_a(g,g)-H)-x^2 d_a/2-C b .
$$
此处用 $g$ 的单窗乘积及 (5) 在 $x=0$ 的版本。在 (1) 的事件 $E$ 上用 Cauchy，补集将密度的下降截到一，得到
$$
       \int\left(1-\frac{d\rho_g}{d\nu}\right)_+ d\nu
          \lesssim \delta+b/\sqrt\delta+b^2/\delta+b .
$$
取 $\delta=b^{2/3}$ 即证 (2)。较大的 $b$ 用总变差至多一。此式对所有预定的 $g$ 一致，尚不能让 $g$ 本身随余图选择。

## 可在余图上再选的端点事件

令 $U=\sum_{i=1}^m g_i=\sum_{j=1}^n h_j$，两份分拆都非负，且事先给定。令 $Z_{ij}=V_a(g_i,h_j)-V_0(g_i,h_j)$。以独立公平符号 $\epsilon_i,\epsilon'_j$ 在 (1) 中取 $g=\sum\epsilon_i g_i$、$h=\sum\epsilon'_j h_j$，得
$$
         \mathbb E_\nu\mathbf1_E\sum_{ij}|Z_{ij}|^2\lesssim d/\delta .
$$
因 $E$ 不依赖符号，$m,n$ 可任意增长。因此 $mn=o(1/d)$ 时，$\sum_{ij}|Z_{ij}|\to0$ 依概率。归一化为端点概率后还有一次范数收敛。这允许在这些端点类别的积上读完余图再任选事件。没有给出相对自身随机边缘的单点密度紧性。
