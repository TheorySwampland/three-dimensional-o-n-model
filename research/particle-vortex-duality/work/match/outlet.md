# 任意缩小内球的费用与外区压强

**分析引理，研究推导待复核。** 用[有上限的接合](cuff.md)的 $A,C,a_*$，$G=A^*$、$c_*=4/(27a_*^2)$ 和[三半次有限部分](../current/end.md)的 $\mathcal E,\Lambda,x_i,b_i$。取 $s=\sqrt T$，$B_i=l_*|b_i|^{3/2}$。在第一重坐标 $y$ 中各端位于 $T x_i$，奇异主部为
$$
      g_i(y)=\frac{b_i(y-Tx_i)}{4\pi|y-Tx_i|^3}.
$$
取 $M\ge1$，$0<\sigma<1/8$，$\sigma^2 M\le M_0$。在各个半径 $\sigma$ 内球给任意 $w_i$，无散且 $|w_i|\le M$。各自定义
$$
      d_i(w_i)=m_s(w_i)+W_i(s,T),\qquad
      W_i(p,q)=4\pi\int_p^q r^2 A(|b_i| e_1/(4\pi r^2))\,dr .
$$
$m_s$ 是[内球固定、外壁自由](cuff.md#内球可读任意细节)的外环极小值。它对给定内场在弱星紧球上下半连续，由极小元的共同紧性和闭约束即得。

令 $\mathcal Q$ 为一只开立方体，包含所有 $x_i$，$F$ 为紧支其中的光滑实一形式，$F_T(y)=T^{-1}F(y/T)$。设 $V$ 在 $T\mathcal Q$ 上满足
$$
 \operatorname{div} V=\sum_i b_i\delta_{Tx_i},\qquad
    V=g_i+w_i\quad(r_i<\sigma),\qquad
   |V-g_i|\le M\quad(\sigma<r_i<s),
       \qquad r_i=|y-Tx_i| .
$$

## 结论

费用记为
$$
   J_T(V)=
      \int_{T\mathcal Q} F_T\cdot V
           -\int_{T\mathcal Q\setminus\bigcup B_\sigma(Tx_i)} A(V)
                  +\sum_i d_i(w_i) .
$$
各项按 $V$ 的局部可积代表计算，外区须有有限费用，未规定立方外壁的通量。

* 给[对数势](../current/end.md#两种截断) $\psi$，在无穷远附近为零，且在有限图的支撑也紧含于 $\mathcal Q$。则
    $$
          J_T(V)\le \mathcal K_\psi(F)+o(1) .                        \tag{1}
    $$
    $T\to\infty$ 时一致于 $M,\sigma,w_i,V$。若只要求 $F$ 取在固定 $C^1$ 有界集，支撑留在同一 $\mathcal Q$ 内，$J_T$ 还有一致常数上界。
* 给一份[光滑径向端试场](../current/end.md#保持纯径向端的逼近) $v$，支在 $\mathcal Q$ 的严格内部。可取在 $T\mathcal Q$ 内紧支的 $V$，有
    $$
              J_T(V)\ge v(F)-\mathcal E(v)-o(1) .                    \tag{2}
    $$
    误差也一致于球内数据。在每个小球外至距最近端点为 $\delta T$ 的区域，$V$ 模至多 $M+C_b\sigma^{-2}$。其余部分模至多 $C_{\delta,v}T^{-2}$。其中 $\delta>0$ 充分小，固定不动。

两式中 $\mathcal Q$ 只需在给定测试和试场后选择。取外壁趋远即可得到同一 $\Lambda(F)$。

## 给球心留自由度

在半径 $s$ 内记费用超过 $m_s(w_i)$ 的部分为 $H_i\ge0$。由[一阶质量界 (3)](cuff.md#内球可读任意细节)有
$$
     \int_{r_i<s}|V|\,|F_T| - H_i
         \le C_F T^{-1}
            \left(1+H_i^{1/2}+s(1+H_i+\log s)^{2/3}\right)-H_i
          \le o(1).
$$
不需要对 $H_i$ 预给定一个上界。取 $\delta>0$ 足够小使各 $2\delta$ 球互离且在 $\mathcal Q$ 内，$\psi$ 在其中为所需对数加常数。对 $s<r_i<\delta T$ 的逐个二进环 $D$，写 $p$ 为其外半径，允许不完整环，置
$$
                H_D=\int_D[A(V)-A(g_i)]\ge0 .
$$
这仍用每层总通量确定平均径向分量。由于 $A\gtrsim|\cdot|^{3/2}$，且单环径向费用有共同上界，
$$
      \int_D |V|\,|F_T|-H_D
              \le C_F (p/T)(1+H_D)^{2/3}-H_D
              \le C'_F p/T .
$$
求和至多 $C''_F\delta$。故全部内部只剩 $\sum_i W_i(\delta T,T)$ 加 $O_F(\delta)+o(1)$。

在余域取势 $\psi(y/T)$，将它在各 $\delta T$ 球内以对应截面值常数延拓。由散度及 Fenchel 不等式，
$$
 \begin{aligned}
     J_T(V)&\le \sum_i\big[W_i(\delta T,T)+ b_i\psi_i(\delta)\big]
               +\int_{\Omega_\delta}T^3 G((F+d\psi)/T)
               +O_F(\delta)+o(1) ,
 \end{aligned}
$$
$\Omega_\delta$ 用第二重坐标 $x=y/T$。固定 $\delta$ 时，$W_i(\delta T,T)\to B_i\log(1/\delta)$，$T^3 G(H/T)\to c_*|H|^3$ 对有界 $H$ 一致。再令 $\delta\downarrow0$ 即 (1)。一致粗界只需固定一份这样的 $\psi$ 和 $\delta$。

对下界，在 $r_i\le s$ 取[接合引理 (2)](cuff.md#外部余场的截断)的试场，半径 $s$ 的内侧已是纯径向。外面直接用 $T^{-2}v(y/T)$，各段相合。在 $s<r_i<\delta T$ 精确支付 $W_i(s,\delta T)$。半径 $s$ 内实窗贡献趋零，因 $H_i=o(1)$。外部源项趋于 $v(F)$，其余的对数极限与[两面逼近](relief.md#两个方向的逼近)相同。由此得 (2)。
