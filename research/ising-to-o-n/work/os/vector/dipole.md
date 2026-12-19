# 两色有限簇的角流与零频条件方差

采用[线状试验](../../ward/rod.md)的三维最近邻、零场、$m_*=0$ 平稳参考态 $\pi$。$N\ge4$。取两个正交内部坐标 $X,Y$，用正坐标定向每条边，写
$$
 j_e=\beta(X_xY_y-Y_xX_y),\quad
 c=\beta\,\pi(X_x X_y+Y_x Y_y),\qquad e=(x,y).
$$
记 $D_l=\{1,\ldots,l\}^3$，$J_{l,i}$ 是接触此盒且沿第 $i$ 轴定向的全部 $j_e$ 之和，
$$
 v_l=(l+1)^{-3}\mathbb E_\pi\operatorname{Var}(J_{l,1}\mid s_{D_l^c}),
 \qquad v=\lim_l v_l=\sup_l v_l\le c .
$$
最后的极限见[条件中心化的变分式](../../ward/rod.md#仅在参考态上的变分读数)。

## 每对簇上的向量

给定各个坐标的绝对值，两种符号独立，均为自由 Ising，耦合分别为 $\beta |X_xX_y|$ 和 $\beta |Y_xY_y|$。由[平稳替换和正交分解](replace.md#任意正交分解)，任一轴上的符号在几乎处处环境均与 Ising 正边界和负边界极限相同。两份条件 FK 均无无穷簇，见[齐向盒的耦合](bridge.md#两个齐向盒的耦合)。给定幅度和两份边，各簇独立取公平符号。

记 $C$ 遍历 $X$ 色簇、$D$ 遍历 $Y$ 色簇。定义
$$
 \begin{aligned}
 a_{CD,e}&=\beta |X_xY_y|\,\mathbf1_{\{x\in C,\ y\in D\}},\\
 d_{CD,e}&=a_{CD,e}-a_{CD,(y,x)},\qquad
 b_{CD,e}=a_{CD,e}+a_{CD,(y,x)}.
 \end{aligned}
$$
保留 $b_{CD}$ 不恒为零的簇对，两个簇可共享顶点。各个向量都只有有限支撑。用 $\sigma_C,\tau_D$ 表示两种簇号，对任意实有限支撑的边权 $f$，
$$
 \sum_e f_e j_e=\sum_{C,D}\sigma_C\tau_D\,\langle f,d_{CD}\rangle,\qquad
 \mathbb E_\pi\left(\sum_e f_e j_e\right)^2
   =\mathbb E\sum_{C,D}\langle f,d_{CD}\rangle^2.                        \tag{1}
$$
这里内积只用每条无向边的正定向。若 $f_e=g_y-g_x$，$g$ 为有限支撑的顶点函数，则
$$
 \boxed{\qquad
 \mathbb E\sum_{C,D}\langle\nabla g,d_{CD}\rangle^2
       =c\sum_e|\nabla g(e)|^2 .
 \qquad}                                                               \tag{2}
$$
这是对角速度 $g$ 的两次局部旋转分部积分，负二次变分的平均就是右端。

在 $C,D$ 中选取最大范数直径较小的一簇，若相等选 $C$。其直径记作 $r(C,D)$，按字典序取这一簇的最小元为根 $o(C,D)$。向量 $d_{CD}$ 的全部非零边都接触该簇。记
$$
 F_{CD}=\sum_{e=(x,x+e_i)}d_{CD,e}\,e_i,\qquad
 \sigma_l^2=\mathbb E\sum_{o(C,D)=0,\ r(C,D)\le l}(F_{CD}\cdot e_1)^2.
$$
这里的求和包括所有 $i=1,2,3$。有
$$
 \boxed{\quad
 \sigma^2:=\lim_{l\to\infty}\sigma_l^2\le v\le c .
 \quad}                                                                \tag{3}
$$
为证，给定幅度、两边图和 $D_L$ 外所有符号，剩余的公平簇号仍独立。条件方差中只要两簇**至少一个**完全在盒内就可能有贡献。先对外面已知的簇号再平均，不同簇对的交叉项消去。因此给 $v_L$ 的下界可取 (1) 中 $J_{L,1}$ 的全部配对平方之和，略掉两簇都碰到外部的项，再除以 $(L+1)^3$。特别只保留两簇中至少一簇直径至多 $l$ 且根距 $D_L^c$ 大于 $l+1$ 的项，每一项就是完整的 $(F_{CD}\cdot e_1)^2$。固定 $l$，由平移不变性送 $L\to\infty$ 即得 (3)。

## 剩余方差必须来自大接触集

固定非零 $g\in C_c^\infty(\mathbb R^3)$，用 $g_R(x)=R\,g(x/R)$。则
$$
 \lim_{l\to\infty}\lim_{R\to\infty}
 R^{-3}\mathbb E\sum_{r(C,D)>l}\langle\nabla g_R,d_{CD}\rangle^2
 =(c-\sigma^2)\int_{\mathbb R^3}|\nabla g|^2 .                            \tag{4}
$$
事实上对固定 $l$，保留的短簇对只须将各边的梯度换成根点处的连续梯度。每对的误差为 $O_{l,g}(1/R)$，根点只在 $O_{l,g}(R^3)$ 个位置。根点零处的短簇对二次型 $\mathbb E\sum F_{CD}F_{CD}^{\mathsf T}$ 是 $\sigma_l^2 I$。虽在较小直径簇中选了字典序根，按平移平均后与任意协变选根方式无关。具体可对根落在大盒中的簇对求和后除以体积，改变选根只影响固定宽度的边带。故坐标反射及置换给出标量形式。短簇对的贡献遂由 Riemann 和给出，再用 (2) 相减。

有一个只看无符号接触量的充分条件。记 $B_{CD}=\sum_e b_{CD,e}$，若
$$
 \mathbb E\sum_{o(C,D)=0}B_{CD}^2<\infty ,                              \tag{5}
$$
则 $v=c$。确实，由 Cauchy，
$$
 \langle\nabla g_R,d_{CD}\rangle^2
 \le B_{CD}\sum_e b_{CD,e}\,|\nabla g_R(e)|^2 .
$$
用平移不变性将第二因子各边的质量从根转移到该边起点，便有
$$
 \mathbb E\sum_{r(C,D)>l}\langle\nabla g_R,d_{CD}\rangle^2
 \le\left(\sum_e|\nabla g_R(e)|^2\right)
       \mathbb E\sum_{o(C,D)=0,\ r(C,D)>l} B_{CD}^2 .
$$
在 (5) 下由 (4) 得 $\sigma^2=c$，再用 (3)。同理，若有沿无界 $R$ 的一致可积性
$$
 \lim_{M\to\infty}\liminf_{R\to\infty}
 R^{-3}\mathbb E\sum_{B_{CD}>M}
            \langle\nabla g_R,d_{CD}\rangle^2=0 ,                     \tag{6}
$$
也足够。因为 $B_{CD}\le M$ 时右端的尾部可用可积量 $M B_{CD}$ 支配，其单位体积和的期望至多 $6\beta M$。由此，若 $v<c$，则任意固定 $M$ 的 (6) 内层下极限都至少为 $(c-v)\int|\nabla g|^2$。这要求大的**接触量**，只存在两种大直径簇并不足够。

## 与泡图的比较

正交符号积分给
$$
 \mathbb E\sum_{C,D}a_{CD,(0,x)}a_{CD,(z,z+y)}
   =\beta^2\pi(X_0 Y_x X_z Y_{z+y})
$$
对 $x,y$ 为任意最近邻位移成立。由[四腿极值](shear.md#有限图的极值)右侧至多
$$
 2\beta^2\big(K(0,z)K(x,z+y)+K(0,z+y)K(x,z)\big),
 \qquad K(a,b)=\pi(X_aX_b).
$$
把一个 $B_{CD}$ 从根转移到相应边的起点，再对各 $z,x,y$ 求和，便得
$$
 \mathbb E\sum_{o(C,D)=0}B_{CD}^2\le C_\beta\sum_z K(0,z)^2 .
$$
在临界泡图发散的情况下，这个最后估计不能保证 (5)。式 (6) 则保留了接触方向的抵消，尚未在三维临界证明它。
