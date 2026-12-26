# 单位强度下的特殊共形 Ward 恒等式

**研究推导，待复核。** 取三维临界自由 XY 的一份归一零场磁聚点 $\Phi$，沿用[有向场腿过程](cloud.md)、[计数变权](activity.md)及[几何伸缩](equality.md)。$t_0p_\Phi'(t_0)=1$，$N=\mathcal N_{\Phi,t_0}$，$\chi=\lim |B_R|^{-1}\operatorname{Var}N(B_R)$，$B_R=[-R,R]^3$。$N(g)$ 将所有点的 $g$ 相加，不区分正负标记。$F$ 可区分标记，是有限个光滑紧支测试点表积分的实光滑函数，函数和导数至多多项式增长。$\mathcal X_v F$ 表各点按速度 $v$ 同时移动的一阶导数。

## 一条判据

固定一个单位向量 $e$，写
$$
     K_e(x)=2(e\cdot x)x-|x|^2e,\qquad Q_k=k+[0,1)^3 .
$$
则 $\Phi$ 共形协变，当且仅当对所有上述 $F$ 有
$$
 \boxed{\quad
    \mathfrak K_e(F):=\mathbb E\mathcal X_{K_e}F(N)
        +\frac6\chi\sum_{k\in\mathbb Z^3}
                 \operatorname{Cov}\big(F,N((e\cdot x)\mathbf1_{Q_k})\big)
       =0 .
 \quad}                                                            \tag{1}
$$
级数由[半空间界 (2)](activity.md#整个半空间的最大相关系数)绝对收敛。结论中的磁维数必为 $\Delta=3-3/\chi$。不需预知伸缩不变，也不需各格距子列的极限相同。

## 从一处活动度到任意小活动度

假设 (1)。对平移 $e$ 后的读数减去原式，因 $K_e(x+e)-K_e(x)=2x+e$，平移不变性消去常向量项，得到
$$
     \mathbb E\mathcal X_x F
          +\frac3\chi\sum_k\operatorname{Cov}(F,N(Q_k))=0 .
$$
平移的计数分格可任意改回，按相交小块拆分即可绝对求和。由[一处取等传到全部剂量](equality.md#一处取等传到全部剂量)，$\Phi$ 伸缩不动，剂量 $u t_0$ 的强度为 $u^\chi$。伸缩协变和正轴压强定标给 $\chi=3/(3-\Delta)$。确实 $p_\Phi(q)=\ell^3p_\Phi(q/\ell^{3-\Delta})$，任意 $\ell,q>0$。

式 (1) 在剂量 $t=u t_0$ 仍成立。对 $F e^{N(g_R)}$ 和 $e^{N(g_R)}$ 用 (1)，这里 $g_R$ 在 $B_R$ 为 $\log u$，在 $B_{2R}$ 外为零，$|\nabla g_R|\le C_u/R$。固定 $R$ 用光滑截断和局部指数矩去掉指数增长的限制，与[计数变权后的商 (5)](equality.md#一处取等传到全部剂量)同样处理。得到变权后的 (1) 外加一项
$$
              \operatorname{Cov}_{g_R}(F,N(K_e\cdot\nabla g_R)).
$$
该权在外环为 $O_u(R)$，由[非齐次估计 (4)](equality.md#有界正的非齐次改权)总误差至多 $C_u(1+R)^4 e^{-c_u R}$，原式右侧也可带线性权逐格过极限。此步只在固定 $u>0$ 送 $R\to\infty$。

## 撤去剂量时的一阶空间矩

取 $n\ge2$ 枚正负号平衡的标记，测试 $f(x_1,\ldots,x_n)$ 为支撑两两互离的紧支光滑单点函数之积。令 $F$ 是按这些标号和位置对所有有序互异点组求和的 $f$。写 $W_t$ 为[阶乘密度 (6)](cloud.md#局部全变差)的极限除以 $(t/2)^n$，$W_0$ 为零场核。对 $\mathcal N_{\Phi,t}$ 的 (1) 除以 $(t/2)^n$。计数与插入点重合的部分给 $\int(\sum_i e\cdot x_i) f W_t$。互异部分扣除均值乘积后，需证带权协方差积分趋零。

在格上用 $h=t H_s$，$a_s,H_s$ 见[全尺度单位](field.md#全尺度单位)。$i$ 标记的位置格点为 $v_i$，$Z=\prod_i z_{v_i}^{\sigma_i}$，$Z_{\hat i}$ 为删去第 $i$ 腿后的积，$X_y=\cos\theta_y$。有
$$
   0\le\operatorname{Cov}_h(Z,X_y)
         \le\sum_i K_h(y,v_i)\langle Z_{\hat i}\rangle_h.           \tag{2}
$$
下界由角反射及 Ginibre。上界在[实场单腿抽取 (4)](../../large-charge/fieldpair.md#实场下的单腿抽取)中分别插入 $z_y,\bar z_y$，相加除二，接场端的两项恰由均值乘积抵消。任意有限图成立，亦可取自由穷竭。

取 $0<t\le1$，$l\ge s$ 使 $H_l\asymp h$。在互离支撑上，插入腿间 $2K_h\le G_0\lesssim_f a_s^2$。$Z_{\hat i}$ 的腿数为奇，再用同一抽取必至少付一次 $M(h)$，其余每腿至多付 $C_f a_s$。结合[横核整行指数尾 (5)](absorb.md#正密度的真实质量)，
$$
 \begin{aligned}
   \frac h{a_s^n}\sum_y(1+|y|/s)\operatorname{Cov}_h(Z,X_y)
      &\lesssim_f (1+l/s)\left[M(h)/a_s\right]^2\\
      &\lesssim_f (l/s)^{1-2\alpha}\ \longrightarrow\ 0
                                      \qquad(t\downarrow0).        \tag{3}
 \end{aligned}
$$
这里 $l/s$ 一致趋于无穷，$\alpha>1/2$。估计无须知道实际维数。先把协方差求和截在有界盒，按阶乘矩收敛将 (3) 传到极限，再按非负性去掉截断。去掉空间权时右侧可只保留 $C_f[M(h)/a_s]^2\lesssim_f t^{2\alpha/(3-\alpha)}$。由[计数导数 (3)](activity.md#计数导数)，极限中 $\partial_{\log t}\int f W_t$ 恰是去掉重合点的协方差除以 $(t/2)^n$，故可按 $d\log t$ 积分至任意正下端。零端用[混合压强 (2)](../risk/background.md)，在固定紧支加 $v\le C_f H_s$，有
$$
  0\le\log E_h e^{v\cdot X}-\log E_0 e^{v\cdot X}
      \le 2\log(2)\sum_x v_x M(h)\lesssim_f M(h)/a_s .
$$
指数自身有界，按非负荷矩差逐项抽出 $f$ 的绝对值上盖，给出 $\int f W_t\to\int f W_0$。这样已足得到所需的积分版小量。

特别，互异部分与均值乘积的差按连续坐标 $y/s$ 读，正是 (3) 上盖的量乘 $f$ 积分，格胞内误差也包含在常数中。让 $t\downarrow0$，留下
$$
    \int W_0\left(\sum_i K_e(x_i)\cdot\nabla_i f
                       +\frac6\chi\sum_i(e\cdot x_i) f\right)=0 .
$$
因 $\operatorname{div}K_e(x)=6e\cdot x$，这是所有互离构形上的分布恒等式
$$
        \sum_i \big[K_e(x_i)\cdot\nabla_i
                          +2\Delta(e\cdot x_i)\big]W_0=0.           \tag{4}
$$
不平衡核恒为零。用空间旋转得到其它方向，在避开极点的紧片上沿流积分，可直接将测试沿反向流搬运再微分。由[特殊共形流与反演](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)，得到反演律。无接触项和矩确定性由[磁场重构](../companion.md)给出，故 $\Phi$ 共形协变。

## 由零场共形协变返回单位过程

设 $\Phi$ 已共形协变。$\chi=3/(3-\Delta)$ 如前。以 $P_{D,q}$ 表只在有界域 $D$ 给实剂量 $q(x)$ 的点表律，即在[大盒磁矩配分](midpoint.md#在大盒中看一次局部统计量)中改用 $\prod_i(q(x_i)/2)$。只需分片连续、边界零测的剖面。记
$$
    \phi_b(x)=\frac{x-b|x|^2e}{1-2b e\cdot x+b^2|x|^2},
       \qquad \Omega_b(x)=(1-2b e\cdot x+b^2|x|^2)^{-1}.
$$
若 $|b|\le c/R$ 且 $c$ 充分小，零场核协变和坐标换元逐表给
$$
   (\phi_b)_* P_{B_R,t_0}
       =P_{\phi_b B_R,q_b},\qquad
          q_b(x)=t_0\Omega_{-b}(x)^{3-\Delta}.                       \tag{5}
$$

两份剖面在固定读数盒的 $d$ 邻域相同且介于两个正数之间，在其余处介于零和固定上界之间，则该读数盒的带局部指数权全变差为 $O(e^{-c'd})$。确实按[大盒内的局部比较](midpoint.md#在大盒中看一次局部统计量)，取共同上盖在邻域内不变，邻域外取常数上界。混合压强用的横核由包含共同上盖的场计算，可撤到全格常正场。两次比较即得。固定点数个读数盒时用其并集亦然。

因此 (5) 的右侧对固定 $F$ 可将域换回 $B_R$，误差一致为 $O(e^{-c'R})$。两边在换域后均有关于 $b$ 的至多多项式增长的二阶导数。左边只需固定局部点数矩，右边分子分母求导后只用 $N(B_R)$ 的固定阶矩和 $\partial_b^j\log q_b=O_j(R^j)$，各单位盒矩一致有界。取步长 $e^{-c'R/2}$ 的差商，在零处一阶导数的差趋零。由 $\partial_b\log q_b|_0=-6(e\cdot x)/\chi$ 得
$$
 E_{B_R,t_0}\mathcal X_{K_e}F
       +\frac6\chi\operatorname{Cov}_{B_R,t_0}(F,N(e\cdot x))
          =o(1).
$$
为传第二项，将 $N$ 按单位盒拆分。对距读数盒 $d$ 的一盒，给该盒内有界实权 $|w|\le1$，把原剂量乘 $e^{\eta w}$，$0\le\eta\le1$。读数均值之差按上述局部比较为 $O(e^{-c'd})$，二阶导数只涉及两个固定盒，故用同样差商得一阶导数即协方差为 $O(e^{-c'd/2})$，对 $R$ 一致。这里读数盒固定在中心附近，另一盒与 $B_R$ 相交时 $d\le C R$，局部比较可取半径 $c''d$。带线性权仍可和。逐格过极限即为 (1)。

判据只需一份正强度过程。它没有给出临界模型上 (1) 的自动成立，也不比较两个不同聚点。
