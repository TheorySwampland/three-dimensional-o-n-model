# 固定算子生成全部光面位移

**条件定理，研究推导待复核。** 用[单向能量收缩](stationary.md)的假设，包括 W、二进压强前缀均值有界、保真空和右楔的一参数酉群 $Z_t$ 与光面测度交换，
$$
       H[Z_{-t}\xi]\le H[\xi]\qquad(t\ge0).
$$
记 $H_\infty$ 为 $Z_t H Z_{-t}$ 沿 $t\to\infty$ 的强预解极限，$H=P_u,\ p=P_v$。$H_\infty$ 不动于 $Z_t$，且 $e^{irH_\infty}$ 在 $r\ge0$ 给右楔内移，由[另一光向的极限平移](stationary.md#另一光向的极限平移)的同一强星极限得到。

## 两个平移作用相同的代数

令
$$
   \mathcal M^Z=\{X\in\mathcal M:Z_tXZ_{-t}=X\ (\forall t)\},\qquad
   \mathcal A=\bigvee_{s\in\mathbb R}e^{isp}\mathcal M^Z e^{-isp}.
$$
则
$$
  \boxed{\begin{aligned}
      &U_f=e^{-iP_f}\in\mathcal A,\\
      &e^{irH} X e^{-irH}=e^{irH_\infty}X e^{-irH_\infty}
                      \in\mathcal A\qquad(r\ge0,\ X\in\mathcal A).
  \end{aligned}}                                                     \tag{1}
$$
第一句适用于所有至多二次增长的连续实 $f$。特别 $Q=P_{y^2}$ 沿整个正向物理平移轨道均与 $Z_t$ 强交换。结论不要求一次项的算子实现。若没有有关 $H_\infty$ 的其它条件，还没有得出 $H$ 自身与 $Z_t$ 交换。

先证第二句。记 $P$ 为 $Z_t$ 的共同不变向量投影，$R_\infty=(1+H_\infty)^{-1}$，$R_0=(1+H)^{-1}$。对任意 $P\xi=\xi$，有
$$
   R_\infty\ge R_0,\qquad
   \langle\xi,(R_\infty-R_0)\xi\rangle
     =\lim_{t\to\infty}\langle\xi,(Z_t R_0 Z_{-t}-R_0)\xi\rangle=0 .
$$
故 $R_\infty\xi=R_0\xi$，即 $P$ 约化两个平移且它们在其上相同。若 $X\in\mathcal M^Z$，则 $X\Omega$ 在 $P$ 上，所以第二句的两个共轭算子作用于真空相同。因 $r\ge0$，两者都在右楔内，按真空分离性相等，后者与 $Z_t$ 交换。两个平移都与 $p$ 交换，推广到 $\mathcal A$ 即得。

## 把交织算子送回固定代数

先取 $f\ge0$ 连续紧支。对 $a,b>0$，置
$$
      D=e^{i(bp-aH)},\qquad D^\infty=e^{i(bp-aH_\infty)} .
$$
当 $b\ge8\|f\|_\infty$，有[交织算子 (2)](implement.md#除掉平均及已有的位移)
$$
     D X D^*=U_f Y,\qquad
     X\in\mathcal M,\quad Y\in\mathcal M',\qquad
     \|X\|,\|Y\|\le1,\qquad
     1-\Re\langle\Omega,Y\Omega\rangle
                           \le\frac{C_f}{b\sqrt{ab}}.                \tag{2}
$$
将等式用 $Z_t$ 共轭，对 $0\le t\le T$ 求平均。$Z_t D Z_{-t}$ 强星收敛到 $D^\infty$，所以在算子弱拓扑读任意两槽时，替换后的平均误差趋零。其余两份平均分别在原来代数的闭单位球内，取共同弱聚点 $X_0,Y_0$，由区间端点平移的有界误差可知它们与 $Z_t$ 交换。于是
$$
     D^\infty X_0 (D^\infty)^*=U_f Y_0,\qquad
                   X_0\in\mathcal M^Z,\quad Y_0\in(\mathcal M')^Z.
                                                                    \tag{3}
$$
真空估计保留。

现在取 $a=1/n,\ b=n$。$Y_0\Omega$ 及 $Y_0^*\Omega$ 均趋于真空，因 $Y_0$ 为收缩且 (2) 成立。在 $\mathcal M\Omega$ 上用对易性，便有 $Y_0\to1$ 强星收敛。把 (3) 的两端用 $e^{iaH_\infty}$ 共轭，左端为 $e^{ibp}X_0e^{-ibp}\in\mathcal A$，右端强收敛至 $U_f$。这一极限利用 $a\to0$，只须交织算子有统一范数界。得 $U_f\in\mathcal A$。实紧支函数用正负部分之差，最后按[光面测度的二阶矩](../action/moment.md#无穷远不留权)取紧支截断，得 (1)。
