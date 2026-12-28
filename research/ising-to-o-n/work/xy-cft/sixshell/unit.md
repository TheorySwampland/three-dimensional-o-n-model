# 单个活动的三次系数给出所有固定倍率共用的两向真壁高度

**原格研究推导，待复核。** 取[代数峰的慢速窗口](../activation/slow.md#结论)、[实际活动的真空坐标上盖](../gas/source.md#结论)及[内端下界](../closure/floor.md#结论)共同的字母层和参数。令 $Z=|z_0|$，$R\asymp d^{-\alpha}$，$f$ 是[活动的完整三次系数](cubic.md#结论)，$a=|f|$。仍用 $P$ 记全格真实联合律，$\gamma=\rho/2$。这里 $a$ 不是实际速度。取 C110 已有非空已见轨道的情形，过到固定超滤使
$$
        a=d^{\gamma+o(1)},\qquad
         v=\lim f/a=\sum_{\chi} c_\chi v_\chi,\qquad
         c_\chi\ge0,\quad \|v\|=1,\qquad U=1/a .
$$
第一式的下界见 C110，另一向亦可由[内端截幅 (2)](activity.md#在单个时刻取高度)及[所有非磁荷的真下限](../activation/floor.md#真壁上的小一阶)取得。轨道上系数相等。若另从已给 $a=d^{\gamma+o(1)}$ 的列出发，以下只需其余输入对该列成立。

## 结论

对底能三的每个非磁物理荷，在 $rR$ 单位取[真实两端律](../pairball/wall.md#两端) $F_r,G_r,\mu_r=F_rG_r\,dP$。即在本单位把一对正底点分别放在中心和无穷远。$r>0$ 先固定，$\lim$ 依次取实际列、缩点及远点极限。对 $c_\chi>0$，有固定 $\delta>0,C<\infty$ 使
$$
 \boxed{\quad
     \sup_{r>0}\limsup \mu_r\left\{
           F_r/U\notin[K^{-1},K]\ \text{或}\
           G_r/U\notin[K^{-1},K]\right\}
                             \le C K^{-\delta}\qquad(K\ge2).
         \quad}                                                     \tag{1}
$$
其中 $F_r$ 上下尾可取 $\delta=1/4$。上确界在极限外，未把所用的真实共形近似推广到随 $d$ 增长的倍率。若 $c_\chi=0$，则每个 $K<\infty$ 有
$$
 \boxed{\qquad
            \sup_{r>0}\limsup
             \mu_r\{\min(F_r,G_r)\le K U\}=0 .
               \qquad}                                             \tag{2}
$$
所以本阶活跃的轨道由实际两端律判定。沿上述同一实际列，单个活动三次项的非零极限方向不依赖所问的固定倍率。还可用[任意归一真预测](planeunit.md)在整面判定。

## 固定倍率下的一份实际列

以 $\lambda_h$ 表[同一末壁的行](../extended/terminal.md#一张固定的远壁)。把 (1) 所引的活动分解从 $R$ 的单位换到 $rR$，三次系数记为 $f_r$。由[整带准确换算](../extended/moving.md#结论)，在 $\kappa$ 为[三次余量](cubic.md#结论)的正幂时，
$$
     f_r=P_{\rm x}T_3(t(R),\log r)f+O_r(d^{\gamma+\kappa}),
       \qquad |f_r|/a\to1,\qquad f_r/a\to v .                        \tag{3}
$$
确实 $r^{-3}$ 被 $(rR)^3$ 正好抵消。原来磁列进入非磁的代价按[实际交叉块 (4)](../activation/block.md#对真实列和换算的结论)至多 $C_r R^3 d^{1/9}d^{\gamma-\epsilon}=O_r(d^{\gamma+2\kappa})$，其余能级同样可并入余项。固定倍率 $T_3\to1$。若用不同终点行，按[终点更换](../activation/row.md#远处由小一阶测试读出)在两端留足余量即可。以下也可直接把 (3) 的主项作为新系数，其余全部留在 $m$ 误差。

任意一组满足[反演对称选择](apex.md#同一份反演对称几何)和 Ga8 的必需精度的正环带，有
$$
        \sup_{r>0}\limsup
           \frac{|r_O^+(t(rR))|+|r_O^-(t(rR))|}{a}
                                    \le C_F\,|P_O v| .             \tag{4}
$$
先在 $r=1$ 用[正向活动上盖 (2)](../gas/source.md#结论)，再用[慢速段内的平移 (3)](reflect.md#对数段内的两个分母)及[反向比较 (1)](reflect.md#结论)。$C_F$ 可依赖固定选择，但不依赖 $r$。所用 Ga7–8 对同一批权允许任意更小的固定单步误差；每次先固定这一精度，再取实际极限。

## 两个低尾

对任意 $\epsilon>0$，选择上述单步精度和有限外行精度充分高。以 $w_r$ 表本轨道的真实正底和，按[正列的真一阶 (4)](../extended/small.md#一组真一阶很小的初端制备)有一份实际列 $V_r$，
$$
          \limsup m_{rR}(V_r-w_r)\le\epsilon,\qquad
            P|V_r|\le |r_O^-(t(rR))|+o(a).
$$
以 $\Lambda_r$ 表[归一长行](apex.md#将整条归一行前移)，同样有 $P|\Lambda_r|\le |r_O^+(t(rR))|+o(a)$。此处 $m_{rR}$ 用真实半宽下标。列在本壁的极限可由正底点和 $|O|^{-1/2}\sum_{\psi\in O}F_{\psi,r}$ 逼近。用 $G_r$ 乘任意指标，保正给
$$
     |O|^{-1/2}\lim\mu_r(G_r\le h U)
               \le C\epsilon+h\limsup |r_O^-(t(rR))|/a .            \tag{5}
$$
对 $F_r$ 的低尾，则以 $F_r\mathbf1_{\{F_r\le h U\}}$ 的群平均配长行。由[真实正向下界的证明](../extended/bracket.md#壁上的概率及实际正坐标)，该输入的正底和系数是 $|O|^{-1/2}$ 乘所留质量。用长行距有限外行的共同误差及[单荷子事件](../pairball/mix.md#在任一子事件上只留同一物理荷)，得
$$
     |O|^{-1/2}\lim\mu_r(F_r\le h U)
               \le C\epsilon+h\limsup |r_O^+(t(rR))|/a .            \tag{6}
$$
这里两次 $C$ 都与 $\epsilon,r$ 无关。若 $P_Ov=0$，先固定任意 $h$，用 (4) 后让 $\epsilon\downarrow0$ 即得 (2)。其余情形先取 $\epsilon$ 小，再取 $h$ 小，给所有固定半径下两种振幅各有至少 $3/4$ 的质量大于 $hU$。

## 两个高尾

设 $c_\chi>0$。取 $0<\xi_0<1/100$。将[平移和的截幅 (4)](activity.md#近处的平移总和)以 $\xi_0$ 代所用的小位移，在 $rR$ 单位施行，得到
$$
       \limsup m_{rR}\!\left(X_r-\sum_\psi c_\psi F_{\psi,r}\right)
                            \le C\xi_0,\qquad
        \limsup\|X_r\|_\infty/U\le C\xi_0^{-3}.                    \tag{7}
$$
因原列取绝对值活动，$X_r$ 可取非负。$m$ 误差中允许先在每一 $\psi$ 上按[真壁识别](../extended/alphabet.md#一枚点的读法)取点极限。这里两次 $C$ 均独立于 $r,\xi_0$。具体地，将原证明的 $n$ 换成 $\# B_{\xi_0 rR}$，高度前因子除 $a$ 外至多 $C\xi_0^{-3}$。各个原格余项的常数可依赖 $r$，但在 (3) 中它们均是严格小量。位置误差在 $rR$ 的本单位用母盒的固定比例小壁估计，只付 $C\xi_0$。所有平移都在同一份字母格上，中心可偏移至最近格胞，额外物理距离趋零。

因 $\sum_\psi c_\psi F_{\psi,r}\ge c_\chi F_r$，在 $F_r>KU$ 上若 $K\ge C'_\chi\xi_0^{-3}$，只须用 (7) 的误差配 $G_r$，故
$$
                     \limsup\mu_r(F_r>KU)\le C_\chi\xi_0 .
$$
对外端，只需先得到一份共同上分位。在本单位的 $J e_3$ 处取同样的 $X_r$，$J>20$ 充分大且先固定，用共轭正底的分量。按[远点强对偶](../pairball/exterior.md#作为内壁上的强对偶界)，将无穷远换为 $J^6$ 乘这一处的共轭正底，配 $F_r$ 的任一子事件只损失 $C/J$。给该点半宽一的小壁，和中心同时切盒。因 $c_{\bar\chi}=c_\chi>0$，有限点可由平移的 (7) 及误差上盖。因此
$$
  \begin{split}
      \limsup \mu_r(G_r>KU)
        &\le C/J+C_\chi J^6 \xi_0+
                C_\chi J^6 \xi_0^{-3}
                     \limsup U P[F_r\mathbf1_{\{G_r>KU\}}]\\
        &\le C/J+C_\chi J^6(\xi_0+\xi_0^{-3}/K).
  \end{split}                                                       \tag{8}
$$
先取 $J$ 大、$\xi_0$ 小，再取 $K$ 大，得两个共同上分位数。这里用的是共同实际层上的平移和，因此不必另外取得任一外点的真角二阶上盖。

## 共同幂

两端各有正质量在共同紧段 $[bU,BU]$。对当前半径分别取倍率 $H$ 的内壁、外壁。由[两壁混合与中心端互斥 (4)–(5)](../extended/quantile.md#一个方向的增量)，对 $\lambda\in(0,c)$ 及 $H\lambda$ 充分大，有
$$
 \begin{aligned}
    \limsup\mu_r\{F_r/U\notin[K^{-1},K]\}
          &\le C\big(\lambda+\lambda^{-3}/K+H^{-\sigma}\big),\\
    \limsup\mu_r\{G_r/U\notin[K^{-1},K]\}
          &\le C\big(H^3/K+H^{-\sigma}\big),
 \end{aligned}
$$
$\sigma>0$ 是该处的谱隙指数。第一行在所问内端为低值时，配外壁的下分位；为高值时，配内壁的上分位。第二行在所问外端为低值时，配内壁的下分位；为高值时，配外壁的上分位。各倍率先在实际列上固定，两行右端与绝对半径无关。第一行送 $H\to\infty$、取 $\lambda\asymp K^{-1/4}$，第二行取 $H=K^{1/(3+\sigma)}$，即得 (1)。
