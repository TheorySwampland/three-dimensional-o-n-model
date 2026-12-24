# 任意内盒真点的带权反射

**研究推导，待复核。** 采用[四枚外腿](outer.md)的三维最近邻、固定有限 $N\ge2$、偶周期磁化率端点 $\beta_*$、内盒 $\Lambda$、$a,t,P,Q$ 及净二荷记录。先取热力学极限。这里不要求任何一枚内根的高度界。

## 结论

取 $b_0\ge256$ 为固定二进整数、$H_t=v_{t/b_0}$，$X_t=B(H_t,H_t)$。用[盒缝的一枚反端](../arrival/weight.md#读出盒缝的局部函数)的记号，给盒缝记录 $\lambda$ 上任意有界实筛选 $h$，在净二荷外取零。置
$$
          U_h=L_h z_P z_Q\bar z_{H_t},\qquad
          W_t(h)=\int h^2 A(P,Q)X_t\,d\omega,\qquad
                       \zeta_t=a/t+\epsilon_t .
$$
$\epsilon_t$ 为[四枚外腿](outer.md#结论)中的几何平均。若 $t\ge C_{b_0}a$，关于距原点 $t/2$ 的六张坐标整面，
$$
       \boxed{\quad
             t\|U_h\|_\Theta^2\lesssim
                        W_t(h)+\|h\|_\infty^2\zeta_t .
             \quad}                                                 \tag{1}
$$
因此对任意 $s\ge t$ 二进，记 $D_t=v_s-v_t$，有
$$
    \boxed{\quad
       \left|\int h A(P,Q)B(H_t,D_t)\,d\omega\right|^2
             \lesssim\mathcal E(t,s)
                          \big[W_t(h)+\|h\|_\infty^2\zeta_t\big].
           \quad}                                                   \tag{2}
$$
$\mathcal E(t,s)$ 为[单桥通量](prefix.md#结论)的费用。取 $h$ 为记录事件 $E$ 乘 $B(H_t,D_t)$ 的符号，可以在该事件上先取绝对值再积分。由[局部通量 (6)](../arrival/weight.md#读出盒缝的局部函数)，(1) 立即给 (2)。

## 在两份反射词中都平均

先取 $|h|\le1$。令半整面位于距离 $t/2-1/2$ 处。按[整体平移 (2)](../plateau/spread.md#整体平移)，取概率 $\mu(x)$，支在极小固定比例 $t/b_0$ 的盒内、高度 $O(t^{-3})$，有
$$
      t\|U_h\|_\Theta^2
          \lesssim\left\|\sum_x\mu(x)\sqrt t\,\tau_x U_h\right\|^2
$$
右边用半整面；同向转移的压缩处理半格差。$L_h$ 连同盒和全部位置同时平移。在此半整面用[实横场割缝](../plateau/seamfield.md#平面副本与实高斯变量)，只需净一荷记录，记为 $\gamma$，单侧积分写 $C_\gamma$，此处 $C_\gamma(R,S;K)$ 加入两正一负腿。半整面的记录和内盒记录是不同的两份资料。

写
$$
         P_x=\sqrt t\,\tau_x P,\quad Q_x=\sqrt t\,\tau_x Q,\quad
         I_x=(P_x+Q_x)/2,\quad H_x=t^{-1/2}\tau_x H_t .
$$
取一枚非负光滑体积窗 $H$ 同时覆盖所有 $H_x$，支在半径 $t/b_0$ 附近的窄环带，高度 $O(t^{-5/2})$。记
$$
       M_x=C_\gamma(I_x,I_x;H),\qquad
       M=\sum_x\mu(x)M_x,\qquad M_*=\max_x M_x .
$$
记 $B_h(x,\gamma)$ 为 $\sqrt t\,\tau_x U_h$ 在 $\gamma$ 上的单侧积分，$\bar B_h=\sum_x\mu(x)B_h(x,\gamma)$。固定 $\gamma$ 后对内盒缝再展开，每份贡献在 $h\ge0$ 时非负。确实两张缝不相交，实横场相加后仍可固定横向坐标作平面角展开。因而 Cauchy 给出
$$
     |\bar B_h|^2
       \le\bar B_{h^2}\bar B_1,\qquad
               0\le\bar B_{h^2}\le\bar B_1\le 2 M .                \tag{3}
$$
最后一步撤掉内盒缝，且 $C_\gamma(P_x,Q_x;H_x)\le 2M_x$。以上等式和不等式先在有限偶周期图成立，缝积分的极限按[内盒记录的极限](../arrival/weight.md#测度及热力学极限)处理。对外部半整面只使用物理反射平方的上极限。

## 固定反端以后用二荷锥

取非负光滑体积窗 $r$，高度 $O(t^{-5/2})$，在靠近 $I_x$ 的区域，和 $H$ 有正比例间隙。令 $V_x$ 是用[正的格点平滑](../plateau/edgeplane.md#正的格点平滑)将 $I_x$ 的每枚点在半径极小固定比例 $t/b_0$ 内作出盒平均后的窗。可取共同的 $r$ 使
$$
           r\ge \sum_x\mu(x)I_x,\qquad r\ge V_x\quad(\forall x).
$$
记
$$
       N=C_\gamma(r,r;H),\quad K_x=C_\gamma(I_x,r;H),\quad
       E_*=\max_x|K_x-C_\gamma(V_x,r;H)|.
$$
此处 $N$ 只在本节作为单侧积分符号。因为 $H$ 非负，把该腿作为固定反号偏导，保留净二荷的稳定性。由[二荷锥 (2)](../plateau/seamfield.md#每张缝的二荷锥)及非负性，
$$
    M_x N\le K_x^2,\qquad K_x\le N+E_*,\qquad
    \left(\sum_x\mu(x)\sqrt{M_x}\right)^2\le N .                     \tag{4}
$$
最后一步使用 $C_\gamma(I_x,I_y;H)\ge\sqrt{M_x M_y}$，再对两个位置平均。

若 $N\ge E_*$ 且 $N>0$，则 $M\le4N$。其余情形用 (4) 的最后一步得
$$
              M^2\le M_* N\le M_* E_* .
$$
代入 (3)，在全部记录上有
$$
             |\bar B_h|^2
                  \le 8\bar B_{h^2}N+4 M_* E_* .                   \tag{5}
$$
小分母处必须保留两份平均，单独对 $M_x$ 用 $K_x^2/N$ 不足以得到此界。

## 单侧最大值

半整面记录的二阶范数在热力学上极限下满足
$$
                            \|M_*\|_2\lesssim1,\qquad
                          \|E_*\|_2\lesssim\eta_t .                \tag{6}
$$
先看固定位置的反射平方，在镜面向支撑移动很小的固定比例 $t$ 后同样成立。$M_x$ 的界直接取绝对值用[逐对抽取](exchange.md#结论)，同侧的两个真点同号，$H$ 高度为体积单位。对 $E_*$ 中的差，完整读数是
$$
                         z_{I_x-V_x} z_r\bar z_H .
$$
按[单真点整词平滑](../plateau/maximum.md#固定点与整词平滑)及[差腿平移展开](../plateau/spread.md#两枚标签的平移平均)，含累积量的分拆总共付 $O(d_t)$。纯二点配对中两枚差腿总共付 $O(e_t^2)$。确实差腿是紧支的格点 Laplace，势一次范数 $O(t^{5/2})$，与 $H$ 有正比例间隙，与 $r$ 同号，跨面配对亦有正比例间隙。因而反射范数为 $O(\eta_t)$。

对 $x$ 的差分写为整词平移差减去未移动的光滑窗的差分。$I_x,V_x$ 都是同一份窗随 $x$ 移动。对每方向至多一次差分，三维格区间上用[最大值估计](../plateau/maximum.md#三个方向的差分)，得到 (6)。光滑窗差分允许带号，在乘 $t$ 后仍有上述定标界。

## 去掉镜侧两枚真点

由 (6)，(5) 右边第二项的积分为 $O(\eta_t)$。第一项与 $N$ 粘回物理图后，在每项中把所有位置移回 $x=0$。保留的 $h^2$ 在原内盒上。镜侧两枚 $r$ 移动后都支在半径 $t$ 的小邻域，高度 $O(t^{-5/2})$。镜侧的 $H$ 亦然。因全部窗口非负，可用[四枚外腿](outer.md#结论)中的 $J_t/\sqrt t$ 的固定倍数同时覆盖三枚镜侧窗，取 $f$ 在相应壳有正下界。于是
$$
     \int\bar B_{h^2}N
          \lesssim \int h^2 A(P,Q)\, t^{-1}
                                    B(H_t,J_t,J_t;J_t)\,d\omega .
$$
这里左边取半整面缝测度，右边取内盒缝测度。由[外四腿 (1)](outer.md#结论)这至多为 $C(W_t(h)+\zeta_t)$。结合 (5) 及两侧平均，得到 (1) 在 $|h|\le1$ 的形式。缩放 $h$ 即得一般结论。
