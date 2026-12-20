# 低一维的边正关联给出四点比较

固定有限图支撑 $G$，边权任意非负，零外场自由单位球面。令
$$
 C_{ij}=s_i\cdot s_j,\quad g_{ij}=\langle C_{ij}\rangle,\quad
 Q=g_{ac}g_{bd}+g_{ad}g_{bc}.
$$
称一个支撑在分量数 $d$ 下满足边正关联，若在其边上取任意非负权，包括零权时，所有支撑内的两条边读数的协方差均非负。

## 分量数递推

设 $N=d+e$，$d,e\ge1$。若 $G$ 加上两条测试边 $ab,cd$ 后，在分量数 $d,e$ 下均满足边正关联，则
$$
 -\frac{2}{N}\frac{\min(d,e)}{\max(d,e)}Q
    \le\operatorname{Cov}_N(C_{ab},C_{cd})\le\frac{2}{N}Q .           \tag{1}
$$
特别对 $d=1,e=N-1$，只需在 $N-1$ 下检验，即有
$$
  -\frac{2}{N(N-1)}Q
    \le\operatorname{Cov}_N(C_{ab},C_{cd})\le\frac{2}{N}Q.            \tag{2}
$$
若 $ab,cd$ 中一条是任意点对，另一条在支撑内，只要求原支撑 $G$ 在 $N-1$ 下有边正关联，则仍有
$$
  -\frac{2(N-1)}{N}Q
    \le\operatorname{Cov}_N(C_{ab},C_{cd})\le\frac{2}{N}Q .           \tag{3}
$$
在 (3) 的假设下，即使两条都不在支撑内，左侧仍然成立。这里关键是把两臂分到两块做异号比较，并在同一块再做一次正号比较。

**证明。** 以 $P,R$ 表示两正交投影，维数分别为 $d,e$，记 $C^P_{ab}=(P s_a)\cdot(P s_b)$，$C^R$ 类似。给定 $r_i=|P s_i|^2$，两组单位方向条件独立。其耦合分别为 $J_{ij}\sqrt{r_i r_j}$ 和 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$。$r$ 的边缘相对独立 Beta 先验的密度为两个方向配分函数的乘积。按[键到半径的格条件](../../continuity/permanent.md#从键到半径再到矩)，两块在原支撑的边正关联保证这个密度满足 FKG 格条件。一个投影点积的条件均值在本块每个半径上不减，只需该点积与所有耦合边的正关联，以及点积均值非负。故在 (1) 的假设下
$$
  \operatorname{Cov}(C^P_{ab},C^R_{cd})\le0,\qquad
  \operatorname{Cov}(C^P_{ab},C^P_{cd})\ge0
$$
且两块可交换。第一式只用条件独立和半径的 FKG，第二式还用本块的两键正关联。因 Ising 的 Griffiths 不等式对任意两点对都成立，取 $d=1$ 时同属第一块的结论无需两条测试边在支撑内，第一式也只需第二块的读数在支撑内。

取正交方向 $X,Y$，令
$$
 T=\operatorname{Cov}(X_a X_b,Y_c Y_d),\qquad
 W=\langle X_a X_cY_bY_d\rangle+\langle X_aX_dY_bY_c\rangle.
$$
由整体旋转展开，
$$
 \operatorname{Cov}(C^P_{ab},C^R_{cd})=deT,\qquad
 \operatorname{Cov}(C^P_{ab},C^P_{cd})=d^2T+dW,\qquad
 \operatorname{Cov}(C_{ab},C_{cd})=N^2 T+N W .
$$
又由[两个交叉配对](../../continuity/cut.md#两个交叉配对)，$0\le W\le2Q/N^2$。于是 $T\le0$ 给上界，$T\ge-W/d$ 及可用时的 $T\ge-W/e$ 给各自下界。

## 树宽二的直接应用

由[树宽二的两键符号](../../continuity/series.md)，对任意 $N\ge2$，只要原图加两条测量边后树宽至多二，就有
$$
          0\le\operatorname{Cov}_N(C_{ab},C_{cd})\le 2Q/N .
$$
若原图树宽至多二，只有 $cd$ 要求在支撑内，则 (3) 对任意另一点对 $a,b$ 成立。第一种情形包括任意多的串并联单元，常数不依赖长度或附加图大小。两条测试边都只按支撑处理，因此可以在第一次求值时取零耦合。

## 对中心问题的限制

(2) 不需要 $N$ 分量图本身的边正关联。相反，即使 (2) 已知，左边仍允许非零负值，不能直接以此完成基于共端点正性的[中心选择](../../switch/spoke.md)。在一般 $N$ 和任意支撑上，本页不提供低一维的边正关联假设。
