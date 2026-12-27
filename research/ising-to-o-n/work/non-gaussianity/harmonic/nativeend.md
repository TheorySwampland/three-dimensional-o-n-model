# 在有效图上由三条同点臂的指定终点消去二荷修正

**研究推导，待复核。** 用[三臂标记式](nativelist.md#结论)的三维最近邻三四分量、零场、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录 $3/2<\rho<2$、严格向外幂及有效图 $q$。本页把[远臂的终点壳](../duplicate/thirdshell.md#结论)用于本盒内的同点三臂。终点密度现在包含一条可变行，既不要求常数行，也不需要在第三根的真实质量上有反射比较。

## 结论

在 $X_0,Y_0$ 两座第一坐标互离的固定内盒，$x\in sX_0$ 任意，有
$$
       \boxed{\qquad
       \sup_{x\in sX_0}\int_{Y_0} a_s(x,y)\,d\mu(y)\to0.
                     \qquad}                                       \tag{1}
$$
故[三臂标记式 (1)](nativelist.md#结论)中只余 $\mathcal W[X^2 L Y^{\mathbf m}]$。特别地，记
$$
     c_i=e(S_i),\quad k_i=\ell(S_i),\quad K_{ij}=V_q(S_i,S_j),
       \qquad \alpha=1/\sqrt2,\qquad d=\alpha b_s/g_s .
$$
则在 $y$ 的格胞一次绝对误差下，
$$
   \boxed{\quad
      \frac{A_{3,x}(S_y,S_y,v)}{A_{3,x}(F)}
          =\frac d3\big[c_y^2\ell(v)+2c_y k_y e(v)\big]+o(d)
                        \quad (|v|\le C F).
        \quad}                                                     \tag{2}
$$
一次误差允许 $v$ 依赖 $x,y$。这是把[两根任意弱腿的末行](nativerow.md#结论)中的两枚普通端放在**同一格点**，且保留三荷的实际单位。由[一枚标记 (4)](nativemark.md#余下两个系数)的一次项，(2) 只须 (1)。

## 读其中一条臂

沿任意 $x$ 列取子列固定普通核极限 $G$ 和 $x/s$ 极限，把 $y$ 盒稍微扩大。用[剩余行的强收敛](nativemark.md#结论)，$c_i,k_i$ 分别有连续的及一次强的极限。$a_i=a_s(x,i)$ 有非负的弱一次极限，因为[小集幂](nativearea.md#结论)给一个大于一的积分幂。以下公式先写格图的量，取限后同字母表示相应极限。位置求和用格胞测度 $\mu$。

在 $F$ 正底区选三个非负光滑磁窗 $u,l,h$，支集分别位于与 $x$ 互离高度的小盒。$u$ 支在稍大 $Y_0$ 内，$l,h$ 的支集与该区留有固定第一坐标间隙。可在 $x$ 的正窗邻域内另选 $l,h$，只须仍同 $x$ 隔开。令
$$
 \begin{aligned}
    h_i^0&=\tfrac13\big[
              k_i e(l)e(h)+c_i\ell(l)e(h)+c_i e(l)\ell(h)\big],\\
    H_i&=h_i^0+\tfrac16 a_i e(l)e(h),\qquad p_i(v)=V_q(S_i,v).
 \end{aligned}
$$
以 $\mathbb E_{u,l,h}$ 表[三条 $x\to F$ 的共表概率](nativecell.md#结论)乘三份真实终点权比 $u/F,l/F,h/F$。它是有限测度。由[三荷的端点联合式](nativerow.md#原格点端点的联合误差)，
$$
          \mathbb E_{u,l,h}1=\int u(i/s)\,h_i^0\,d\mu(i)+o(1).
$$
$u(i/s)$ 指未放大前的光滑函数值。记第一条臂的实际时间为 $T_i,T_{i\to j}$。在 $i,j$ 属于扩大后的 $Y_0$ 且与彼此、与 $u$ 支撑均有第一坐标间隙时，有
$$
 \begin{aligned}
   \mathbb E_{u,l,h}(T_i/b_s)&\simeq \alpha H_i p_i(u),\\
   \mathbb E_{u,l,h}(T_{i\to j}/b_s^2)
       &\le \alpha^2 p_j(u)\!
           \left[ H_i K_{ij}+
                C(1+k_i+a_i)\big(p_j(l)+p_j(h)\big)\right]
                         +o(1).
 \end{aligned}                                                      \tag{3}
$$
误差在 $i,j$ 的一次绝对均值下取，首行只要求单个 $i$ 的间隙。

给出计数。用 $V=z_x/V_q(x,F)$，$C_i=\sqrt{2/g_s}\,s_i^3$ 表第三实色，窗按同样磁单位。首行在
$$
  \frac{\langle V^3\bar S_i^2
      [z_u\bar z_l\bar z_h-C(u) C(l)\bar z_h-C(u)\bar z_l C(h)]
                   \rangle_q}{\lambda_3 d}
$$
中计算。方括号只去掉 $u$ 接 $l,h$ 的配法。余下 $u$ 必接 $i$，按时间切口为 $(12/\alpha)\mathbb E_{u,l,h}(T_i/b_s)$，因有 $3!$ 种起腿、两种 $i$ 腿。用[三色标记式](nativelist.md#结论)还原普通磁矩，少配一对的校正去掉相位后取正号。主项中三枚起腿按 $e,e,\ell$ 匹配 $i,l,h$，给 $12 h_i^0 p_i(u)$。校正项给 $2a_i e(l)e(h)p_i(u)$。这是第一式。

第二行计算
$$
       \frac{\langle V^3\bar S_i^2 S_j C_j C(u)
                                    \bar z_l\bar z_h\rangle_q}
                              {\lambda_3 d^2}.
$$
将 $j$ 处先取 $(S_j+\epsilon^2\bar S_j+
\mathrm i\sqrt2\,\epsilon C_j)^2$，这是同一根零方向平方乘固定系数。插值取 $\epsilon$ 一次项，再除以 $2\mathrm i\sqrt2$。$j$ 自己的校正项至少带 $\epsilon^2$，因为 $V$ 与这个方向的收缩是 $\epsilon^2$。第三色只能接 $u$。$S_j$ 若接 $i$，给 $12H_i K_{ij}p_j(u)$。若接 $l$，所余项为
$$
     2p_j(u)p_j(l)
          [c_i^2\ell(h)+(2c_i k_i+a_i c_i)e(h)] ,
$$
接 $h$ 的项交换两窗。真实表只留 $S_j$ 接 $i$ 的非负配法，即为 $(12/\alpha^2)\mathbb E_{u,l,h}(T_{i\to j}/b_s^2)$，由此得 (3)。同一三条臂的方向及指定编号在两式中未变。

## 壳平均

取 $u$ 紧支于 $Y_0$ 内。第一条的真实终点记为 $B$，位置除以 $s$。令
$$
       \tau=\frac1{s^3 b_s}\sum_i T_i\delta_{i/s},\qquad
       Z_r=\frac1{\alpha I_r}\int\varphi_r(y-B)\,\tau(dy),
                  \qquad I_r=\int\varphi_r G .
$$
取[合格半径](../frame/ring.md#以首铃所在的壳计数) $r\downarrow0$，$\varphi_r$ 是支于 $r\le|y|\le2r$ 的固定光滑概率剖面之放缩。于是 $I_r\asymp G(r)\to\infty$ 且 $\|G*\varphi_r\|_\infty\lesssim I_r$。在极限密度中记
$$
                M=\int u(z)h^0(z)\,dz,\qquad H=\int u(z)H_z\,dz .
$$
这里 $H_z$ 用上节的弱一次极限。证明
$$
 \begin{gathered}
      \lim_{r\downarrow0}\lim_s\mathbb E_{u,l,h} Z_r=H,
              \qquad \sup_r\limsup_s\mathbb E_{u,l,h} Z_r^2<\infty,\\
      \limsup_{r\downarrow0}\limsup_s\mathbb E_{u,l,h} Z_t Z_r
               \le \int H_y\,\frac{((G\varphi_t)*u)(y)}{I_t}\,dy
                            +C/I_t
                   \qquad (t\text{ 固定}).
 \end{gathered}                                                     \tag{4}
$$

对任一固定的一、两壳，先使 $i,j,B$ 两两第一坐标有固定间隙。按 (3) 在各个小盒以连续乘积测试逼近即可，第一条臂的终点可用 $u$ 的任意非负光滑子窗，后两条不变。再去间隙。确实在扩大 $Y_0$ 内，最大高度 $\epsilon$ 薄层的 $\tau$ 质量趋零于任意固定次均值。用[相对小集幂 (1)](nativearea.md#结论)取 $k\theta>1$，对 $O(1/\epsilon)$ 个加厚层的 $k$ 次上界求和即可。乘其余各时间用总量高矩，三份终点权比有界。参考积分的 $G$ 短边局部可积，$H_y,k_y,a_y$ 只有第一处变量上的一次积分，各壳固定时亦可去掉间隙。此处先取格距极限，再撤去高度限制。

于是第一矩恰用 $((G\varphi_r)*u)/I_r$ 测 $H_y$，所得函数一致趋于 $u$。在第二矩中，较早的时间位于 $t$ 壳、较晚的位于 $r$ 壳时，主积分为
$$
     \frac1{I_t I_r}\int u(z)\varphi_t(y-z)\varphi_r(w-z)
                  H_y\,G(y-w)G(w-z)\,dz\,dy\,dw .
$$
当 $r\ll t$ 且 $t$ 固定，$G(y-w)$ 可换成 $G(y-z)$，得 (4) 右端首项。反序时先对较晚的 $t$ 壳取固定间隙上界，余下小壳没有短边，至多 $C_t/I_r$，因先积终点可用 $H_y$ 的一次范数。同壳时 $G(w-z)\lesssim I_r$，另一根边用壳行和，最后对 $z$ 积分同样只需 $H_y$ 一次可积。余项中的 $p_j(l),p_j(h)$ 在壳区有界，先积晚壳，再积终点，至多 $C/I_t$（反序为 $C/I_r$）。这就给出 (4)。

右端随 $t\downarrow0$ 趋于 $H$。取足够稀的一列使 (4) 的对角上界有界，且任意两个不同壳的交叉上极限至多 $H+o(1)$，误差随其中较大的半径趋零。对前 $n$ 份壳取算术平均。先格距后 $n\to\infty$，一次均值趋于 $H$，二次均值上极限至多 $H$。对总量趋于 $M$ 的有限测度作 Cauchy 得 $H^2\le M H$。但
$$
                    H-M=\tfrac16 e(l)e(h)\int u(z)a_z\,dz\ge0 .
$$
故相等。可取 $l,h$ 满足 $e(l)e(h)>0$，遍历所有非负 $u$ 便得 $a$ 的弱极限为零。初始 $a_s\ge0$ 且一致可积，故在内盒的一次范数中趋零。$x$ 的列任意，证得 (1)。

这个结论对当前图上的 $\ell$ 仍保留一根独立的行。它给的是三根起腿在另一处**至多两次**的公式，不将另一处直接变成三次。
