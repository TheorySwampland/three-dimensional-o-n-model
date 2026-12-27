# 一次真实邻温跨越还要支付的零场曲率

研究推导，待复核。三维最近邻，固定有限整数 $N\ge3$。$\beta$ 可取周期磁化率端点 $\beta_*$，更一般地取任一 $m_*(\beta)=0$ 且 $S(\beta)=\infty$ 的温度，$S$ 是单实分量磁化率。用[同温方差](../pressure/remainder.md)的 $U,X^\square$ 和零场偶周期极限，写
$$
 H_B=\frac1{|B|}\operatorname{Var}_{\beta,0}\sum_{i\in B}U_i,
   \qquad H_0=\sup_B H_B,\qquad
 Q(t)=p(\beta+t,0)+p(\beta-t,0)-2p(\beta,0).
$$
$B$ 遍历非空有限集。下文 $H_B,H_0,Q$ 全在原温度读，$s=S(\beta\pm t)$ 在指定的新温度读。两种符号独立适用。

## 结论

第一，若 $t\downarrow0$ 的一列满足
$Q(t)/t^2\to H_0<\infty$，则沿该列
$$
 \boxed{\qquad t^{3/4}S(\beta\pm t)\longrightarrow\infty .\qquad}  \tag{1}
$$
而且对任意 $A>0$，在该列充分晚处有
$$
   S(\beta\pm t)\gtrsim X_{\lfloor A t^{-2/3}\rfloor}(\beta),
   \qquad X_l(\beta)=\sum_{x\in Q_l}\langle s_0^1s_x^1\rangle_{\beta,0},
                                                                    \tag{2}
$$
比较常数不随 $A$ 变化。这里没有用普通盒和的相对下增长。

第二，有一条可直接在有限尺度使用的必要条件。取 $t$ 充分小，$s<\infty$，令
$$
     h=c_0 s^{-11/6},\qquad
     \epsilon=\frac{Q(4t)}{h}\left(\frac{t}{h}+\log(2/h)\right).
$$
$c_0$ 为充分小的固定常数。对每个 $B$ 同时有
$$
 \boxed{\quad
      Q(t)\ \ge\ c s^{-8/3}
          + t^2\{H_B-C |B|\epsilon-C |B|^2\epsilon^2\}.
       \quad}                                                        \tag{3}
$$
常数与 $B$ 的直径无关。特别，若 $H_0<\infty$，且某些 $\kappa,\theta>0$ 使所有小 $t$ 和所有大 $\ell$ 满足
$$
       Q(t)/t^2\le H_0+C t^\kappa,\qquad H_{Q_\ell}\ge H_0-C\ell^{-\theta},
                                                                    \tag{4}
$$
则
$$
    \boxed{\qquad
       t^{3/4+\eta}S(\beta\pm t)\longrightarrow\infty
       \quad \text{对每个}\quad
        0\le\eta<\min\left\{\frac{3\kappa}8,\frac{3\theta}{76\theta+96}\right\}.
    \qquad}                                                         \tag{5}
$$
(4) 是附加条件，尤其没有在 $\beta_*$ 假定零场的温度二阶差商等于格点能量和。当 $Q(t)/t^2$ 有界时，[原邻温界](../pressure/envelope.md#同一温差下的另一项收益)已给 $t^{-3/4}$ 下界。这次保留了该曲率中由实际零场能量预测的部分，未对热响应指定符号。

## 两个方向共同保留的二阶型

写 $P_\lambda(u)=p(\lambda,u)-p(\lambda,0)$，$M_\lambda(u)=\partial_u p(\lambda,u)$。令
$$
        L(\lambda,u)=\inf_{a\in\mathbb R}
            (p_{\beta\beta}+2a p_{\beta h}+a^2p_{hh})(\lambda,u)
              \qquad (u>0).
$$
沿连接 $(\beta-t,0),(\beta+t,2h)$ 的线段作积分，得
$$
 \begin{aligned}
 Q(t)&\ge 2P_\beta(h)-P_{\beta+t}(2h)
                         +t^2\int_{-1}^1(1-|v|)L(\beta+vt,(1+v)h)\,dv.
 \end{aligned}                                                      \tag{6}
$$
要读另一侧的 $s$ 只需将 $vt$ 换成 $-vt$，增压也换侧。沿线二阶导数非负，在内部使用常规导数，趋近零场的端点按凸性取极限。

由[联合下极限 (5)](../pressure/remainder.md#立方体的全部线性组合)，当 $t,h\downarrow0$，积分下极限至少为 $H_0$。在 (1) 的假设下只须对 $s<\infty$ 的子列证明，$s\to\infty$ 由[倒数幂连续](../disorder/slope.md#体极限)。用[弱场下界](../disorder/average.md) $P_\beta(h)\gtrsim h^{16/11}$ 和 $P_{\beta+t}(2h)\le2s h^2$。取 $h=c_0 s^{-11/6}$ 即得
$$
          2P_\beta(h)-P_{\beta+t}(2h)\ge P_\beta(h)\ge c s^{-8/3}.
                                                                    \tag{7}
$$
(6) 给 $s^{-8/3}=o(t^2)$。对 (2) 另取 $l=\lfloor A t^{-2/3}\rfloor$ 与 $h=(l^3 X_l)^{-1/2}$，[零场窗比较](../response/ratio.md#三个同尺度量)给 $P_\beta(h)\gtrsim l^{-3}$。从 (6) 得 $2s h^2\ge 2P_\beta(h)-o(t^2)$，每个固定 $A$ 都可将误差吸收，常数不读 $A$。

## 一致于位置的短词比较

现在取 (7) 的场，取消 (1) 的曲率假设。记 $q=Q(4t)$。由 (6)–(7)，$P_\beta(h)\le q$。对 $|\lambda-\beta|\le t$，以 $(\lambda,h)$ 为中点，一端 $(\beta,2h)$、一端 $(2\lambda-\beta,0)$，有
$$
        P_\lambda(h)\lesssim q,\qquad
             M_\lambda(u)\lesssim q/h\quad(0<u\le2h).               \tag{8}
$$
确实，扣除零场支撑直线后各零场点的余项非负且至多 $q$。用 $P_\beta(2h)\le4P_\beta(h)$ 和 $M_\lambda(2h)\le 2 M_\lambda(h)\le4P_\lambda(h)/h$。

对至多 $k$ 枚单位实分量的乘积 $F$，位置任意，正场有
$$
     |\partial_\lambda\langle F\rangle_{\lambda,u}|
           +|\partial_u\langle F\rangle_{\lambda,u}|
                           \lesssim_k M_\lambda(u)/u.                \tag{9}
$$
在偶周期图将每项导数展开为协方差之和。用[两窗分解 (1)](../../../ising-to-o-n/work/periodic-threshold/factor.md#有限图结论)分开 $F$ 与另一个单点或单边。每个端点只用一次横向核的行和，该和由 Ward 等于 $M_\lambda(u)/u$。这里需要两根空轴。可在正场先积分再送周期，或用正场的[内盒指数比较](../response/reach.md#正场应用)传导数。

先在 $\beta$ 从零场走到 $h$，再定场走到 $\lambda$，最后沿 $\lambda$ 走到 $u$。则
$$
 \left|\langle F\rangle_{\lambda,u}-\langle F\rangle_{\beta,0}\right|
      \lesssim_k \epsilon (1+|\log(u/h)|).                          \tag{10}
$$
首段用 $\int_0^h M_\beta(y)\,dy/y\lesssim(q/h)\log(2/h)$。事实上在 $[h^{24},h]$ 用 (8)，其下用[撤场模](../pressure/gradient.md#共同的压强模)与零磁化给 $M_\beta(y)\lesssim y^{1/23}$，再用 $q\gtrsim h^{16/11}$。零场极限在此只用无磁化时的平移不变态分类。第二段费用为 $O(t q/h^2)$，末段为 $O((q/h)|\log(u/h)|)$。不需要对邻温的零场态选向。

## 读出有限集合的曲率

在[有限集合的二阶型 (4)](../pressure/remainder.md#立方体的全部线性组合)中令
$V=\sum_{i\in B}U_i,\ W=\sum_{i\in B}X_i^\square$，得到
$$
      L(\lambda,u)\ge
       \frac1{|B|}\left(\operatorname{Var} V-
                  \frac{\operatorname{Cov}(V,W)^2}{\operatorname{Var}W}\right).
$$
$\operatorname{Var}W\gtrsim |B|$，因为 $W$ 的每点系数非负、总和为 $|B|$，其支撑不超过 $8|B|$。取平方和较大的一个棋盘子格，给定另一格后各点独立，单点方差有统一正下界。按 (10) 逐项比较二至四枚实分量，原温度零场的混合项为零。置 $d_u=1+|\log(u/h)|$，于是
$$
       L(\lambda,u)\ge H_B-C |B|\epsilon d_u
                                     -C |B|^2\epsilon^2 d_u^2 .
$$
在 (6) 中 $d_{(1+v)h}^2$ 的积分有统一界，结合 (7) 得到 (3)。

最后若 $s\le C_1 t^{-3/4-\eta}$ 沿子列成立，则 $h\gtrsim t^{11/8+11\eta/6}$，按 (4) 有 $\epsilon\lesssim t^{1/4-11\eta/3}$。取 $\ell=\lfloor t^{-a}\rfloor$，其中
$$
       \frac{8\eta}{3\theta}<a<\frac13\left(\frac14-\frac{19\eta}3\right).
$$
(5) 的范围保证此区间非空。于是 (3) 右边的两项误差和 $t^2(H_0-H_{Q_\ell})$ 均为 $o(t^{2+8\eta/3})$，而 $s^{-8/3}\gtrsim t^{2+8\eta/3}$，与 (4) 的第一式矛盾。
