# 三荷旋转将第二侧限制到横向核的更高水平

**研究推导，待复核。** 在四分量[两端旋转](window.md)的同阶序列上，选取该页 (1) 的 $\mathcal G$ 时，另要求 $c_3(p,x)\lesssim u^9$。这由[同阶表 (4)](../fieldpower/physical.md#同阶序列)给出。沿用 $E,\mathcal Q_x,L_{xi},b_i=G_{yi}H_{xi}$ 及 $f=(X-cu)_+\wedge ((C-c)u)$，$0<c<C$ 固定。

## 结论

记 $\lambda_b$ 为 $p\in\mathcal G$ 上以 $b_i\partial_i f$ 加权的 $\mathcal Q_x E$，位置 $i$ 遍历所有普通点。则
$$
 \boxed{\qquad
       \lambda_b\{L_{xi}\le u^\eta\}=o(u^{13})
                   \qquad\left(\frac{90}{29}<\eta<10\right).
           \qquad}                                                  \tag{1}
$$
这将[第二侧 (1)](../fieldpower/boundary.md#结论)中的 $7$ 降到 $90/29$。选 $c$ 充分小、$C$ 充分大时，$\lambda_b$ 总质量与 $u^{13}$ 同阶。因 $\sum_i L_{xi}=M/h\asymp u^{-6}$，对每个 $\varepsilon>0$，可取至多 $O_\varepsilon(u^{-264/29-\varepsilon})$ 个预定位置承载除去 $o(u^{13})$ 的全部质量。相比之下，[第一侧 (9)](window.md#位移限制)在任意 $o(u^{-16})$ 个预定位置上的质量均可略去。这里 $264/29=6+90/29$。

## 两次提高荷数

对普通点 $i\ne x$ 用单位角 $\omega$ 记
$$
 F_{a,b}=\langle \omega_x^a\omega_i^b\bar\omega_y^{a+b}\rangle,\qquad
 V=F_{1,0},\quad B=F_{0,1},\quad U=F_{1,-1},\quad W=F_{1,-2}.
$$
此处 $B$ 沿用[第二侧的圆周记号](../fieldpower/boundary.md#两类跨线)，不是 $xy$ 二荷。置
$$
 R_i^k=\langle z_y^k\bar z_x^{k-1}\bar z_i\rangle,\qquad
 B^k_{\rm end}=\langle z_y^k\bar z_x^k\rangle .
$$
这里 $R_i^k$ 同时在 $x,y$ 定义。对 $k=2,3$，
$$
 E\sum_i R_i^k H_{xi}\partial_i f
    = E f\big(B^k_{\rm end}-kY B^{k-1}_{\rm end}\big)
    \lesssim u^{1+k^2},\qquad p\in\mathcal G .                      \tag{2}
$$
确实对 $z_y^k\bar z_x^{k-1}\bar w_x f$ 作[同一个复转动](window.md#两个方向)，上界用 $f\le Cu$ 和 $E B^k_{\rm end}=c_k(p,x)/(k+1)$。因此任取 $D\ge1$，在 $\lambda_b$ 中可同时限制
$$
                  R_i^2\le D u^3 G_{yi},\qquad
                  R_i^3\le D u^8 G_{yi},
$$
其余部分至多 $O(u^{13}/D)$。

另可限 $r_x,r_y\ge\delta$，损失 $O((\delta+u^2)u^{13})$。确实在第一次旋转 $b$ 侧取测试 $X\psi$，$\psi$ 是 $r_x$ 或 $r_y$ 从 $\delta$ 到 $2\delta$ 由一降到零的截断，按[第一侧端点](window.md#第一侧的端点)同样处理。此处 $b_x=(1-r_x)X$ 的截断导数用 $E[X^4\mid r_x]\lesssim u^4 r_x^2$，$b_y=r_yY$ 的用 $E XY\lesssim u^4$。

于是保留部分上 $V\asymp u$，且
$$
             F_{1,1}\lesssim u^3 B,\qquad
             F_{2,1}\lesssim u^8 B,\qquad B\lesssim u U .           \tag{3}
$$
前两式除出半径，最后一式用 $F_{1,1}U\ge V^2 B^2$。隐常数允许依赖 $D,\delta,c,C$。

## 一个逐表乘积界

在 (3) 上，
$$
             \boxed{\quad
                B W\lesssim u^{-2}
                         F_{3,-1}^{1/15} F_{4,-2}^{14/15}.
                   \quad}                                          \tag{4}
$$
按[双角 Gram](../disorder/move.md#圆周上的三点)，对整数对 $a,b$ 有 $F_{a+b}F_{a-b}\ge F_a^2F_b^2$。下表给出所用的全部比较及其重数。

| $a$ | $b$ | 重数 |
|---|---|---:|
| $(1,0)$ | $(1,-1)$ | 34 |
| $(1,0)$ | $(1,0)$ | 36 |
| $(2,-2)$ | $(1,0)$ | 3 |
| $(2,-1)$ | $(1,0)$ | 1 |
| $(2,-1)$ | $(2,-1)$ | 8 |
| $(2,0)$ | $(1,-2)$ | 9 |
| $(2,0)$ | $(1,0)$ | 9 |
| $(3,-2)$ | $(1,0)$ | 6 |

相乘并约去公共因子，再用[整数方向的对数凹性](../xy/interval.md#不同边权及任意荷)得
$$
 \begin{aligned}
      V^{241} U^{67}W^{15}
         &\le B^{34}F_{3,-1}F_{4,-2}^{14}(F_{1,2}F_{3,0})^9\\
         &\le B^{34}F_{3,-1}F_{4,-2}^{14} F_{2,1}^{18}.
 \end{aligned}
$$
第二行只沿 $(1,-1)$ 方向取中点。乘 $B^{15}$，右侧除两个反号荷因子外至多
$C' u^{144}B^{67}\lesssim u^{211}U^{67}$。这给 (4)。

## 位置计数

取 $M^2\le L_{xi}\le u^\eta$。$x$ 本身不在此范围。按[单位角导数](../fieldpower/volume.md#条件角上的四个读数)，逐表有
$$
           b_i\partial_i f\lesssim r_i^{-1/2}H_{xi} B W .
$$
把 (4) 代入，用 Hölder 及[两类跨线 (3)](../fieldpower/boundary.md#两类跨线)，$F_{3,-1}$ 和 $F_{4,-2}$ 乘回 $r_i^{-1/2} H_{xi}$ 后在 $\mathcal Q_x E$ 的上界分别为
$$
              C' M^3 L_{xi}^2,\qquad C' M^3 L_{xi}^3 .
$$
故在上述保留部分上，
$$
                  \lambda_b(i)\lesssim u^{13}L_{xi}^{44/15}.
$$
求和时拿出 $u^{29\eta/15}$，余下 $\sum_i L_{xi}\asymp u^{-6}$，由 $\eta>90/29$ 得 $o(u^{13})$。$L_{xi}<M^2$ 的部分直接用[第二侧 (1)](../fieldpower/boundary.md#结论)。最后令 $\delta$ 下降、$D$ 上升即得 (1)。本页仍不排除两个方向由不相交的位置分别完成转动。
