# 开迹的两个条件预测和残余方向

考虑有限图的 $O(d)$ 铁磁球面模型，$d\ge4$，轴场 $H=L+R$ 沿 $T$，$L,R\ge0$，两者支撑不交。取任一横轴 $Y$，记 $K_{ij}=\langle Y_iY_j\rangle$，$\gamma=L^{\mathsf T} K R$。下文按开迹逐次删边，每步保留当前位置和未删的全部重数。两端颜色在这个状态上的条件均值各自给出精确的平方变差界。

## 局部递推

以 $k$ 标记普通边和场边的非负整数重数，$n_i=n_i(k)$ 是在 $i$ 的总度，$e$ 也表示相应重数的单位向量。按边展开指数，令 $Z(k)$ 表示该项对配分的贡献，已经乘 $\prod_e J_e^{k_e}/k_e!$，并除以原图配分，场边的 $J_e$ 为 $H_i$。记 $w_i(k)$ 为同样的项再插一个 $T_i$。球面偶矩的配对展开表明两者非负，$\sum_k Z(k)=1$，$\sum_k w_i(k)=\langle T_i\rangle$。普通边没有自环。

在 $w_i(k)$ 中沿额外的一腿走到某根场腿，它一定在 $L$ 或 $R$ 上结束。在这两种终点上分开点权，记 $w_i^L,w_i^R$。若其中一项取负重数，约定为零。置 $c_i(k)=n_i(k)+d-1$，则
$$
 c_i(k) w_i^L(k)=L_i Z(k-e_{i,\rm field})
                  +\sum_j J_{ij} w_j^L(k-e_{ij}).                      \tag{1}
$$
右源同理。事实上，当前插入腿的伙伴有 $k_{ij}$ 种选择通向 $j$，用掉一条边其阶乘恰消。球面 $n_i+1$ 阶矩降至 $n_i-1$ 阶，分母少一个 $c_i$。若这一步接到场腿就终止。走过的开放段均是固定的 $T$ 色，不产生额外维数因子。把两个端点都换为 $Y$ 色可见 $\sum_k w_i^L(k)=(KL)_i$。

定义从过去一侧来的非负函数
$$
 c_i(k)\phi_i^L(k)=L_i+\sum_j J_{ij}\phi_j^L(k+e_{ij}).               \tag{2}
$$
取从零起迭代的极限，$\phi_i^R$ 同理，$\phi=\phi^L+\phi^R$。只要 $w_i(k)>0$，这些值都有限，见下文的访问总质量。事实上对任意 $k$ 它们都有限，且只依赖各点度数 $n_x(k)$。沿 (2) 展开，走过某一顶点第 $j+1$ 次时分母为 $n_x(k)+d-1$ 加上此前在该顶点积累的边端数，至少为 $d-1+j$。长 $l$ 的项分母至少有 $\lfloor(l+1)/|V|\rfloor !$ 的因子，而有限图上的步数和边权只给指数增长。每一条路径项对各初始度数是一次因子倒数的乘积，故有所有阶交替差分号，也可将每个因子按 $1/c=\int_0^\infty e^{-ct}\,dt$ 展开。

## 历史状态上的质量

在原配对图中标记一根场腿为起点，走到其配对迹的另一端。对所有起点求和，不另归一。令 $\xi,\eta$ 分别是起点和终点属于 $L$ 的指示函数。由换色或反向，
$$
               \int \xi(1-\eta)=\int(1-\xi)\eta=\gamma.               \tag{3}
$$
这里和下文的积分号表示这份有限迹测度。状态 $x=(i,k)$ 是已经用掉起始场腿、到达 $i$ 而尚未继续选伙伴时的剩余图。从该状态到 $y=(j,k-e_{ij})$ 的转移概率为
$J_{ij}w_j(k-e_{ij})/(c_i(k)w_i(k))$，停止概率由 (1) 的第一项给出。初始质量为 $H_iw_i(k)$。这是 Markov 过程，因为固定已走的部分后，未走图的权仍是 (1) 的插入腿权。每次移动严格降低总重数，故同一状态最多访问一次。

状态质量和有向移动质量分别为
$$
 \begin{aligned}
 M(i,k)&=c_i(k)\phi_i(k) w_i(k),\\
 P_{xy}&=J_{ij}\phi_i(k)w_j(k-e_{ij}).                               \tag{4}
 \end{aligned}
$$
按已走部分的步数直接累加即为 (2) 的各次迭代。迹总长度至多是原图边副本总数，标记起点仍只添一个重数因子，各次矩有限。以下忽略零质量状态。在状态 $x$ 上记
$$
              a_x=\frac{\phi_i^L(k)}{\phi_i(k)},\qquad
              b_x=\frac{w_i^L(k)}{w_i(k)} .
$$
它们分别是 $\xi,\eta$ 的条件均值。给定有向移动 $x\to y$，两者独立且均值分别为 $a_x,b_y$。由 Markov 性，$b$ 沿正向揭示是鞅，$a$ 沿反向揭示是鞅。补上真实的终止标签后，正向平方变差至多是用起始信息预测 $\eta$ 的均方误差，取 $\xi$ 为预测即可。反向同理。于是
$$
 \boxed{\quad
       \sum_{x\to y}P_{xy}(a_x-a_y)^2\le2\gamma,\qquad
       \sum_{x\to y}P_{xy}(b_x-b_y)^2\le2\gamma .
       \quad}                                                        \tag{5}
$$
这里仅取有向移动，不含停止。两项均可先对有界揭示时间使用鞅等距，再令时间增大。

在物理图上给定一个普通有向边 $ij$，另有
$$
 \sum_{x\to y:\,i\to j}P_{xy}
      =J_{ij}\langle T_iT_j-Y_iY_j\rangle .                           \tag{6}
$$
切去所标记的有向边副本，把切开后两段各用不同的横色，两个方向的计数分别按原迹取向。得到
$J_{ij}\langle Y_i Z_j (H\cdot Y)(H\cdot Z)\rangle$，其中 $Z$ 是第二个横轴。依次作 $T,Z$ 和 $T,Y$ 的整体旋转即得 (6)。此式也可直接由[横向开迹的过边次数](../ising-ii/prism/uniform.md#开迹的长度限制)得到。

## 只留一个点态偏差

取 $f$ 在 $L$ 上为一，$R$ 上为零，并设 $f_x=f_i$。写
$$
 {\cal C}(f)=\sum_{x\to y}P_{xy}(f_x-f_y)^2
             =2\sum_{\{i,j\}}J_{ij}(f_i-f_j)^2
                           \langle T_iT_j-Y_iY_j\rangle.
$$
定义依赖于当前点及背景度数的量
$$
 \mathcal D_f(j,k)=
      \sum_i\frac{J_{ij}\phi_i(k+e_{ij})}{c_j(k)\phi_j(k)}(f_i-f_j).
$$
它是按反向过程走一步时的平均增量，若到达初始状态则取零。由 (3) 及路径上的望远镜，
$$
 2\gamma=\int(\xi-\eta)(f_{\rm start}-f_{\rm end})
         =\sum_{x\to y} P_{xy}(a_x-b_y)(f_x-f_y).
$$
拆出 $a_x-a_y$，对这一项使用 (5)，再对其余项按到达状态求和，有
$$
 \boxed{\quad
   \left|2\gamma-\sum_y M(y)(a_y-b_y)\mathcal D_f(y)\right|
               \le\sqrt{2\gamma{\cal C}(f)} .
 \quad}                                                              \tag{7}
$$
还可在 $\mathcal D_f(j,k)$ 中减去任意仅依赖物理点 $j$ 的实数。因为反向后经过 $j$ 的总次数不变，故 $\sum_k M(j,k)(a_{j,k}-b_{j,k})=0$。因此剩下的只涉及后验之差和本地反向增量的条件协方差。函数 $\phi$ 不需要全部的剩余边重数，只用剩余度数，故在此项中也可将 $b$ 按当前位置和剩余度数再条件平均。

若 $\mathcal D_f$ 支在无场带 $B$，置
$$
 C_B=\sum_{y\in B} M(y)(a_y-b_y)^2,\qquad
 E_B(f)=\inf_{h}\sum_{(j,k):j\in B} M(j,k)(\mathcal D_f(j,k)-h_j)^2.
$$
这里 $y\in B$ 指物理点在 $B$。逐步 Jensen 得 $E_B(f)\le{\cal C}(f)$，且
$$
                    2\gamma\le
     \sqrt{2\gamma{\cal C}(f)}+\sqrt{C_B E_B(f)} .                    \tag{8}
$$

## 自由柱上的后果

取[四维条件模型](sharpness/quaternion.md#四维子空间)，原维数 $N\ge5$，两端方向同为 $cX+bT$，$b,c>0$，$b^2+c^2=1$，齐次中间场沿 $X$。横向核记作 $K_{\rm full}$，$z=K_{\rm full}(L+R)$。在 $B$ 内取线性剖面，斜率区两侧各留出一层。用上横线表示对原模型给定四维空间正交补的投影后再平均。由该页 (7)，
$$
      \bar\gamma=b^2 L^{\mathsf T}K_{\rm full} R,\qquad
      \overline{\mathcal C(f)}
           \le C n^{-2}\sum_{i\in B} z_i^2 .
$$
若 $m_*=0$ 而精确中心异常，由[两端方向选择](hodge.md#两个不同平面的整体旋转)式 (6) 的同一证明，可选到 $\bar\gamma\gtrsim A/(n\log(2n))$ 且 $\sum_B z_i=o(n^2\bar\gamma)$。其中只用两端在 $X$ 方向有固定正投影，不需额外分量彼此正交。故由 $z_i\le1/c$ 得
$$
 \overline{\mathcal C(f)}=o(\bar\gamma),\qquad
 \boxed{\quad
    \overline{\sum_y M(y)(a_y-b_y)\mathcal D_f(y)}
                        =(2+o(1))\bar\gamma,\qquad
    \overline{C_B}/\bar\gamma\longrightarrow\infty .
 \quad}                                                              \tag{9}
$$
最后一步是对 (8) 的平均应用 Cauchy。可将 $C_B$ 中的 $b$ 换成按位置和度数的再次条件预测。此处 $a_y,b_y$ 是开迹上的左端预测，和场方向常数 $b$ 不同。

因此若只在这些显著传输的样本中，按位置和度数后的两个条件预测之差有 $\overline{C_B}=O(\bar\gamma)$，就能排除中心异常。单独的正反两次鞅平方变差界 (5) 已同时成立，不能将它们直接视为这条条件预测之差的界。

## 固定度数下的相邻两点

对普通边 $i\to j$，令 $\eta=n(k)+\mathbf e_j$，其中 $k$ 是到达 $j$ 后的剩余重数，$\mathbf e_j$ 是**点**坐标的单位向量。则在 $i$ 出发前的剩余度数正好是 $\eta+\mathbf e_i$。给任一非负整数向量 $\eta$ 定义
$$
 U_i^L(\eta)=\sum_{k:\,n(k)=\eta-\mathbf e_i} w_i^L(k),\qquad
 V_i^L(\eta)=\phi_i^L(\eta+\mathbf e_i).
$$
第二式只写 (2) 中的初始度数。添上对应的右端量得到 $U_i,V_i$。空和取零。把 (4) 在同一 $\eta$ 内相加，有
$$
 \boxed{\quad
 \text{经过 }i\to j\text{ 且起点在 }L,\ \text{终点在 }R\text{ 的质量}
            \quad=J_{ij} V_i^L(\eta) U_j^R(\eta) .
 \quad}                                                              \tag{10}
$$
右边是只固定端点颜色和两次访问先后次序的乘积。特别地，固定 $\eta$ 和到达点 $j$，知道这次不是初始到达时，前一步位置的条件律正比于 $J_{ij}V_i(\eta)$。去掉 $j$ 必非初始到达的条件，则分母改为
$$
                    H_j+\sum_i J_{ij}V_i(\eta).
$$
这一描述不涉及未来的角度读数或同度数内各边如何分配。

因此在 $U_j>0$ 时，(7) 中的反向增量恰是如下量，
$$
 D_j(\eta)=
 \frac{\sum_i J_{ij}V_i(\eta)(f_i-f_j)}
      {H_j+\sum_i J_{ij}V_i(\eta)}.
$$
将未来预测换成 $U_j^L/U_j$，过去预测为
$$
 A_j(\eta)=\frac{L_j+\sum_i J_{ij}V_i^L(\eta)}
                 {H_j+\sum_i J_{ij}V_i(\eta)} .
$$
若分母为零则无访问。于是 (7) 的剩余项也可写成
$$
 \sum_{j,\eta}
  [U_j(\eta)A_j(\eta)-U_j^L(\eta)]
                    \sum_i J_{ij} V_i(\eta)(f_i-f_j).               \tag{11}
$$
对中段内部的线性 $f$ 和均匀竖边，在单一球面模型上最后一和只涉及上、下两邻点的 $V$ 之差。若四维条件化后竖边权已改变，就须保留相应的 $J_{ij}$。

## 固定度数后的过去预测差

对全部普通点同时增加一条强度 $h>0$ 的形式自环，即在每个点将常数 $e^{h/2}$ 展成 $\exp(h s_i\cdot s_i/2)$。原自旋律不变。自环重数给度数加两，(1) 及 (2) 中相应的和增加一项
$$
 h w_i^L(k-e_{ii}),\qquad h\phi_i^L(k+e_{ii}).
$$
每个自环两端都能被插入腿选中，故系数正好为 $h$。这也可直接在偶矩配对中核算。所有上述证明仍成立，普通边的 (6) 不变。现在把对角 $J_{ii}$ 置为 $h$，其余 $J_{ij}$ 不改，按新图计算 $U,V,A$。若 $V_i>0$ 记 $A_i^+(\eta)=V_i^L(\eta)/V_i(\eta)$。则
$$
     \sum_{i,j,\eta}J_{ij}V_i(\eta) U_j(\eta)
                     (A_i^+(\eta)-A_j(\eta))^2\le2\gamma.           \tag{12}
$$
确实，(5) 的第一项中两个预测都只取决于已经固定的度数信息，按 (10) 的无标号版本聚合即可。特别是保持相同的 $\eta$ 时，两种过去预测的差有
$$
   h\sum_{i,\eta} V_i(\eta) U_i(\eta)
                     (A_i^+(\eta)-A_i(\eta))^2\le2\gamma.
$$
用 $(x+y)^2\le2x^2+2y^2$，可在 (12) 中让起点和终点都用 $A$，代价是将权改成
$\min(J_{ij}V_iU_j,hV_iU_i)$，并只对 $i\ne j$ 求和。此时右边可取 $4(1+\deg_{\max})\gamma$，其中 $\deg_{\max}$ 为普通邻点数上界。故在同一度数剖面中，已能控制单一来源方向的预测随位置的平方变化。即使如此，(11) 所涉及的两个方向间的偏差仍需另估。
