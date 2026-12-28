# 长低速窗口内仍能取一枚真实的近核方向

**原格推导，待复核。** C144 采用 [C142](endpoint.md#附近聚点都在同一磁零层图上) 的荷群阶数局部最小聚点 $Q$，用 [C137](hull.md#时间权) 的实际段、$s_i$ 为到两端步数，$w_i$ 为全局速度包络加格长尾。取 [C143](bend.md#两份估计) 的任意固定 $P>6$，$v_i=|V(t_i)|$，$D_i=D_*(t_i)$。本页 $D_i$ 指真实对称矩阵，原字母混合距离只在引用 C137 时使用。

## 结论

若 W 失败，有 [C139 (1)](epoch.md#结论) 的一列窗口，$a=|e_i|=d^{\gamma+o(1)}$，$d=r_i\to0$，$a s_i\to\infty$，每一固定 $C>0$ 的 $|j-i|\le C/a$ 内有 $\sup w_j=o(a^2)$，且在中心
$$
           \boxed{\quad v_i\asymp w_i\ge s_i^{-P/2},
                     \qquad v_i>0,\qquad
                    |D_i V(t_i)|=o(a v_i).\quad}                  \tag{1}
$$
因此可以同时在 [C140 (3)](static.md#有限速度谱) 取 $z_j$、$v_*$ 与一枚实单位方向 $u=\lim V(t_i)/v_i$，得
$$
      \boxed{\qquad
       u\in S_{\rm m}\oplus S_{\rm bot},\qquad
       P_0u=u,\qquad D_0u=0,\qquad
       \big\langle u,(1+P_{\rm m})\mathcal C(v_*,v_*)\big\rangle=0 .
                \qquad}                                            \tag{2}
$$
并未要求 $u$ 的磁分量非零。

## 假定没有同时的选择

对每个第二种内点写 $a_i=|e_i|$。若 (1) 的整份断言不成立，则在某固定邻域及晚期门槛有常数 $B\ge1$、$\lambda,c_1>0$，使下列四种情形覆盖所有第二种内点。
1. $a_i s_i\le10(B+2)$。
2. $w_i<s_i^{-P/2}$。
3. $a_i s_i>10(B+2)$，且 $\max_{|j-i|\le B/a_i} w_j\ge c_1 a_i^2$。
4. $\sqrt{\Lambda_i}=|D_i V(t_i)|/v_i\ge\lambda a_i$。

确实同时让 $B$ 趋于无穷、$\lambda,c_1$ 趋零，若有四者均不满足的列，则按 [C139 末节](epoch.md#恢复整个窗口的活动) 已有全部窗口条件，且由第二项不满足及端尾上盖得 $v_i\asymp w_i$。以下按上述顺序取首次满足者分类，第三种用 [C139 的邻近分配](epoch.md#只用附近最先累计的速度)。第一类和第二类可能相交。另称第四类中 $w_i<\epsilon_0 a_i^2$ 的点为慢点，$\epsilon_0>0$ 按 C143 的 $\lambda$ 选定。第四类其余点的速度至少是活动平方的固定倍。

## 先修正速度模的差

取 [C141 的原函数](smooth.md#结论) $\bar{\mathcal E}_i$，在 $m_i<(C_0/2)r_i^{-\delta}$ 处置零。令
$$
               E_i=\bar{\mathcal E}_i+q\,\Delta_-v_i
$$
其中 $q>0$ 固定充分小。只在余量足够时加此项，其余置零。对每一内点，由 [C143 (1)](bend.md#两份估计) 及 C141 得
$$
 \begin{aligned}
      E_{i+1}-E_i &\ge c_2(w_i^2+v_i\Lambda_i)
                      - C r_i^{2\rho-2\epsilon}-\mathrm{tail}_i
                                     &&\text{第一种内点},\\
      E_{i+1}-E_i &\ge c_2(w_i^2+v_i\Lambda_i)
                      -\varepsilon_1 w_i a_i^2-\mathrm{tail}_i
                                     &&\text{第二种内点}.
 \end{aligned}                                                       \tag{3}
$$
先用 $q$ 使速度二阶差中 $C q w_i^2$ 只耗原来一半的正项。$c_2>0$ 可较小，$\varepsilon_1>0$ 可在其后任意预定。对第四类 $v_i\asymp w_i$ 且 $v_i\Lambda_i\gtrsim\lambda^2 w_i a_i^2$，所以末行的负项可由该点自身吸收。

## 分配与端尾

把**第二类与第四类慢点**统称为慢步。置
$$
        F_i=w_i+\sqrt{v_i\Lambda_i}
               +\begin{cases}
                   r_i^{\beta+\delta},&\text{第一种内点},\\
                   a_i^2,&\text{第二种内点中的第一类及第三类},\\
                   0,&\text{其余位置}.
                 \end{cases}
$$
在第四类非慢点仍有 $a_i^2\le C F_i$。

对第一种按 [C138](brake.md#分配原函数的增量) 分配 $r_i^{2\beta+2\delta}$，第三类按 [C139](epoch.md#只用附近最先累计的速度) 分配 $q_0 a_i^4$。仍令总支出各不超过 $(c_2/8)w_j^2$。在第一类另在本点加上 $q_0 a_i^4$，它不超过 $C_B s_i^{-4}$。对第一、三类，取 $\varepsilon_1$ 足够小使 $\varepsilon_1 w_i a_i^2\le(c_2/8)w_i^2+(q_0/2)a_i^4$。第二类的误差 $C w_i a_i^2$ 至多 $C s_i^{-P/2}$，在本点加上这一份固定上盖即可。全部指数尾也一并按 $C_P s_i^{-P}$ 计入。

记 $E_i'$ 为加入两种实际分配后的原函数，再按 [C139 的端部累加](epoch.md#短于倒数长度的端部) 把本点附加的上盖合成非减数列 $z_i$，得 $E_i''=E_i'+z_i$。取 $P_1=\min(4,P/2)>3$，有
$$
 \begin{gathered}
           |z_i|\le C s_i^{1-P_1},\\
      E_{i+1}''-E_i''\ge c_3 F_i^2 \qquad(i\text{ 内点}),\\
         |E_i'|+|E_{i+1}'|\le C F_i^{1+\theta}
                                  \qquad(i\text{ 内点且非慢步}).    \tag{4}
 \end{gathered}
$$
最后一行仍由 C136 的两种上盖及 C139 的切口费用得出。注意在第一类，尽管 $a_i$ 很小，$F_i$ 中仍有 $a_i^2$。速度修正项在相邻两端总共至多 $C(v_i\sqrt{\Lambda_i}+w_i^2)+\mathrm{tail}_i$，这里 $v_i\sqrt{\Lambda_i}\le C\sqrt{w_i}F_i+\mathrm{tail}_i$。尾部在非慢内点可由 $F_i\gtrsim r_i^{\rho+\epsilon}$ 支付。参数 $\theta$ 如 C139，特别 $\theta\le1/2$。对慢步只用第二行。

## 同时取根和加斜率

令 $\phi(x)=\operatorname{sgn}(x)|x|^{\theta/(1+\theta)}$，取
$$
                A_i^\circ=\phi(E_i'')+q_2 K_i ,
$$
其中 $K_i$ 是 C143 的归一斜率，$q_2>0$ 足够小。存在 $p_0>1$，$P_0>2+2/\xi$ 使每步有
$$
         \boxed{\qquad
            w_i\le C(A_{i+1}^\circ-A_i^\circ)
                          + C s_i^{-p_0}+C m_i^{-P_0} .
                \qquad}                                           \tag{5}
$$
核实各类情况。
* 在非慢内点，按 (4) 在 $F_i\ge s_i^{-(P_1-1)/(1+\theta)}$ 时有 $\Delta\phi(E_i'')\ge c F_i$，否则差仍非负，$F_i$ 本身已小。用 C143 (1) 的末行，取 $q_2$ 足够小。此处 $p_0=\min(2,(P_1-1)/(1+\theta))>1$。
* 在慢步，$\Delta\phi(E_i'')\ge0$。若是第二类，$w_i\le s_i^{-P/2}$，用 C143 (1)。若是第四类慢点，正满足 C143 (2)，用其 (3) 得到 $c_\lambda q_2 w_i$ 的正增量，扣去 $C s_i^{-2}$ 即可。这里不把 $F_i$ 本身放到左侧。
* 非内点有 $r_i\le C m_i^{-1/\delta}$，$w_i\le r_i^{\gamma+\eta}$。按 C139 的原估计和 C143 (1)，$|E_i'|+|E_{i+1}'|\le C m_i^{-c'/\delta}+C_Ps_i^{-P}$，速度修正也只须按其模界 $Cw_i+\mathrm{tail}_i$。由 $z_i$ 非减及 $\phi$ 的 Hölder 上盖，取 $\delta$ 足够小。指数尾可用任意大幂计费，故得 (5)。

## 在固定邻域排除首出

(5) 的全部局部估计都按缩邻域中的最坏列证明。若每个固定邻域均有足够晚的反例段，就从递缩邻域各取一段及其失败的位置。上游实际表的深度和共同精度对该列适用，和 C137 相同，故可以取一份固定邻域及晚期门槛。要求其闭包还在 [C142 (4)](endpoint.md#附近聚点都在同一磁零层图上) 的邻域内。

在这份固定邻域中取首次离开段 $[a_0,b_0]$。沿这些段，**全部** $r_i$ 一致趋零。确实任取其中一列时刻，在子列上有磁聚点 $P$，同一报告的极限为 $q_P$。由 C142 (4)，$f(x(P))=0$ 且 $q_P=p(x(P))$。按[主化距离上盖](../sixshell/divide.md#输入和结论)，各自所选的参照参数趋于 $x(P)$，故混合距离趋零。大盒只须用半宽权。再用[全局速度趋零](../equator/global.md#作用于整个尾部)，得 C137 的 $A_i$ 一致趋零，于是其包络 $r_i$ 也如此。这一步的作用在于 (5) 只控制长度，不能再从其左侧逐点反推混合距离。

取固定大整数 $M$，在 $l=a_0+M,\ r=b_0-M$ 之间求和。两端在实段趋晚后均为非内点。$|E_l'|+|E_r'|$ 的上极限至多 $C M^{-c'/\delta}+C_P M^{-P}$，$|z_l|+|z_r|\le C M^{1-P_1}$。$K$ 由 $v/(v+\tau)$ 乘有界量控制，故两端上极限至多 $C M^P e^{-cM^{c'}}$，因为全局包络在晚期趋零。于是
$$
              \lim_{M\to\infty}\limsup_{\rm 段}
                         \sum_{j=a_0+M}^{b_0-M}w_j=0 .
$$
额外求和尾用 $p_0>1$ 及 $\xi P_0>2$。最外各固定 $M$ 步本身在晚期趋零。由[实际磁矩速度](../copy/speed.md#实际磁坐标)，起端和离开端的所有固定互离磁矩相同，矛盾。故不可能有上述四类的覆盖，得 (1)。最后 $v_i\asymp w_i$ 及[激发消失](../extended/excitation.md#结论)给 $u\in S_{\rm m}\oplus S_{\rm bot}$。按 C140 (3) 的同一有限维谱取极限，再用 $|D_i u_i|/a\to0$ 即得 (2)。
