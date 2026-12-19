# 整段切缝插值的二次余项与完全切断

在[主文](proof.md)的自由截面上，时间方向取 $\beta_\chi$，层内边权 $0<J_e\le\beta_\chi$ 在每层相同。选一组层内边并取 $0\le h_e\le J_e$，令 $J_e(t)=J_e-t h_e$，$0\le t\le1$。允许 $t=1$ 时截面不连通。记相对中性能量为 $E_p(t)$，临界全格自由态点积为 $G$。对于每个 $e$ 任选一个端点 $x_e$，写
$$
 \mathcal V(h)=\sum_{e,f}h_e h_f\sum_{n\in\mathbb Z}
             G(n,x_e-x_f)^2 .
$$
这个二次型采用原来三维模型，与实际减弱过的背景无关。以下有
$$
 \boxed{\quad
 0\le E_p(t)-E_p(0)
 \le t E_p'(0)+ C t^2\mathcal V(h),
 \qquad 0\le t\le1 .\quad}                                            \tag{1}
$$
其中 $C$ 与 $R,p,J,h$ 一致。初始导数可用[切缝比较](seam.md)、[贯穿开迹估计](trajectory.md)或[内区真空比较](integrate.md)估计。这里余项没有荷数因子，也不需对改变后的带荷态作微分估计。

若 $J(1)$ 的连通分支为 $D_1,\ldots,D_m$，在分支上用实际残留的边及自由侧壁计算 $E_j^{D_i}$，则
$$
 \boxed{\quad
 E_p(0)\ge
 \min_{j_1+\cdots+j_m=p,\ j_i\ge0}\sum_i E_{j_i}^{D_i}
 -E_p'(0)- C\mathcal V(h),\qquad p\ge0 .\quad}                          \tag{2}
$$
这给出减去中性基态以后的完全切断公式。对于整条直缝，二次余项的上界仍大于所需的能标。

## 各扇区的凸性

设 $U_h=\sum_e h_e\cos(\theta_x-\theta_y)$，$M_t$ 是乘以 $e^{-tU_h/2}$ 的算子。则 $K(t)=M_t K(0)M_t$。在每个荷扇区上，$\lambda_p(t)=\|K(0)^{1/2}M_t\|^2$。在任意两实参数之间作复带仿射插值，沿两个边界直线新增的右端因子是幺正乘算子。由于 $U_h$ 有界，三线定理对任意单位向量间矩阵元成立，再取上确界即知
$$
 F_p(t)=\log\lambda_p(t)
$$
凸。这个论证只用层内相互作用的乘法结构，不需要假设非零荷上的自旋积分为正概率。$t<1$ 时正边连通，首特征值单重，因而 $F_p$ 可微。两个扇区的凸函数相减得
$$
 E_p(t)-E_p(0)-t E_p'(0)\le F_0(t)-F_0(0)-tF_0'(0).                   \tag{3}
$$
$E_p$ 随减弱不减，可在[固定两点荷的有限柱](collision.md)上应用 Ginibre 增边，再取长柱对数率。$t=1$ 由算子范数连续得到。

## 中性曲率的时间尾

在有限长 $N$ 步柱中取 $Z_N(t)=\langle 1,K(t)^N1\rangle$，等价于自由端层内边计半。则 $(\log Z_N)''$ 为所选层内能量之和的方差，首尾层只取半权。任意两个边点积 $C_{ab}=s_a\cdot s_b$、$C_{cd}=s_c\cdot s_d$ 满足
$$
 0\le\operatorname{Cov}(C_{ab},C_{cd})
 \le\tfrac12\big(G(a-c)G(b-d)+G(a-d)G(b-c)\big)
 \le C G(a-c)^2.                                                       \tag{4}
$$
第一步由[能量比较 (1)](../embedding/energy.md)及[复 Wick 界](../loop/overlap.md)，然后将实际有限图增边到临界全格。最后一步只在全格使用相邻点移动比较，因 $G(z+u)+G(z-u)\le C G(z)$ 对任意单位方向 $u$ 成立。这是[有界荷移位 (3)](../embedding/energy.md)在满格耦合下的直接应用。这样常数不要求实际减弱后的 $J_e(t)$ 有一致正下界。

因此 $0\le (\log Z_N)''\le C(N+1)\mathcal V(h)$。时间和收敛，因为[临界红外界](../infrared/scale.md)给 $G(n,x)\le C/(1+|n|)$。在 $0,t$ 间积分，除以 $N$，再令 $N\to\infty$。中性首向量与常函数有正重叠，故 $N^{-1}\log Z_N(t)\to F_0(t)$。在零点附近凸函数导数也收敛，由两侧差商夹逼即可，此处允许在零左侧小幅增强耦合，只用固定有限截面的首特征投影，不在该处使用 (4)。这证明 (3) 右侧至多 $Ct^2\mathcal V(h)$。

式 (2) 由 $K(1)$ 按分支作张量分解得到。第 $p$ 扇区是各分支荷总和为 $p$ 的直和。中性最大特征值是各分支中性最大值的积。因每个分支的能量是偶函数且对正整数不减，可配对消去相反单位荷而不增加能量，故只需在非负整数分配中取最小值。

## 具体尺度

若是单条直缝，令 $d=2$。若是全部层内边，令 $d=3$。写 $D_d$ 为对应的过零坐标平面或全空间，$B_d=\sum_{x\in D_d,|x|_\infty\le32R} G(x)^2$，则
$$
 \mathcal V(h)\le C R^{d-1} B_d\|h\|_\infty^2.                            \tag{5}
$$
端点可选在同一缝侧，或利用相邻移动比较。每行对 $|n|\le R$ 的和至多 $C B_d$，端点的边重数至多四。对 $|n|>R$ 按二进壳 $s<|n|\le2s$，其中 $s=R,2R,\ldots$。记 $X_R=\sum_{|x|_\infty\le R}G(x)$。由[滑动红外界 (1)](../infrared/scale.md)，远尾每行至多
$$
 C R^{d-1}\sum_s s\left(\frac{X_R}{R^2 s}\right)^2
 \le C R^{d-6} X_R^2\le C B_d.
$$
$d=3$ 时最后一步是 Cauchy–Schwarz。$d=2$ 时先由坐标压缩 $X_R\le(2R+1)\sum_{x\in D_2,|x|_\infty\le R}G(x)$ 再用 Cauchy–Schwarz。最后乘所选边数得 (5)。

以临界原图起步，所选边均取 $h_e=\beta_\chi$，记 $T=\mathcal T_R$，$H_d=\max\{\sum_{x\in D_d,|x|_\infty\le32R}G(x),\sqrt{R^dB_d/T}\}$。初始导数与对数减弱的初始导数相同。将[内区比较的导数界](integrate.md)代入，在近线性窗口顶荷 $P\asymp T$、$R E_P(0)\le C_0 P$ 时得到
$$
 \max_{1\le p\le P}\frac{R E_p(t)}p
 \le C(C_0)\left(1+t H_d+t^2\frac{R^d B_d}{T}\right),\qquad 0\le t\le1.    \tag{6}
$$
这里先估计 $P$ 再用整数凸性，包括完全断开时的连续极限。相比直接积分对数导数得到的指数损失，(6) 对非微小改变给出多项式损失。取整缝 $t=1$ 时 $R^2 B_2/T$ 仍可能很大，(2) 尚不能由各子盒的能量下界推出临界大电荷超线性。
