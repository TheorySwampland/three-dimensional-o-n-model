# 任意实场下，标记路在相邻点改换方向的费用

**研究推导，待复核。** 在[实向量 Wick 比较](../../continuity/real-wick.md)中，同一位置的全部高斯槽可以共用一枚收缩矩阵。保留矩阵直到取回球面，就能在普通路上选择一条无向实轴，既支付各点二次势在该轴的投影，又支付沿每条格步改变轴的费用。后者允许不同位置各只用部分颜色作分隔。

## 路上的轴

有限图，固定整数 $N\ge2$，单位球面，$\mathbf X_i=\sqrt2s_i$。作用为
$$
    \sum_{i<j}J_{ij}s_i\cdot s_j+
        \sum_i h_i^\top\mathbf X_i
                 -\tfrac12\sum_i\mathbf X_i^\top B_i\mathbf X_i ,
           \quad J_{ij}\ge0,\quad B_i=B_i^\top\succeq0 ,
$$
场向量任意。取 $J_{ii}=0$。写 $Z(q)$ 为把每个自旋换成 $\sqrt{q_i}s_i$ 后的角配分。记 $\mu^{h,B}_{xy}$ 为标记核在 $\mathbf X$ 单位下从 $x$ 到 $y$ 的未归一普通路，只沿普通边，不能接场或二次项。对步列 $x=i_0,\ldots,i_l=y$，每次停留有实际时间 $a_j>0$，$T_i=\sum_{j:i_j=i}a_j\le1$。该步列的测度是
$$
       \prod_{j=1}^l(J_{i_{j-1}i_j}/2)
       \prod_i(1-T_i)^{N/2-1}
            \frac{Z(\mathbf1-T)}{Z(\mathbf1)}
                                    \prod_{j=0}^l da_j .
                                                                    \tag{1}
$$
这沿用[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)；下文也直接通过高斯槽得到 (1)。

给每个访问位置 $i$ 选择一根实单位向量 $u_i$，重访时仍要使用同一根。定义
$$
  \mathcal W_B(\gamma)=
     \max_{(u_i)}
       \exp\left(-\sum_i T_i\,u_i^\top B_i u_i\right)
      \prod_{j=1}^l
          \left(\frac{1+(u_{i_{j-1}}\cdot u_{i_j})^2}{2}\right)^{1/2}.
$$
则
$$
     \boxed{\qquad
     \|\operatorname{Cov}(\mathbf X_x,\mathbf X_y)\|_{\rm op}
              \le\int \mathcal W_B(\gamma)\,d\mu^{h,B}_{xy}(\gamma).
               \qquad}                                             \tag{2}
$$
特别当 $B_i=w_i I$ 时取同一根轴即为最大，余图配分中 $e^{-\sum w_i(1-T_i)}$ 的时间部分恰与 $\mathcal W_B$ 抵消。一般情形下，把每个 $B_i$ 同时加一份标量阵仍有同样的抵消。只用 $B_i\succeq0$ 和 $\mathcal W_B\le1$ 就回到原标记核上界。

## 同一位置使用同一收缩

用[球面逼近](../../continuity/real-wick.md#由实高斯回到球面)中的大整数 $m$，$M=\operatorname{diag}(mI+B_i)$，
$$
 \begin{aligned}
     H&=M^{-1/2}(I-M^{-1/2}(J\otimes I_N)M^{-1/2}/2)^{-1/2},\\
     G&=H H^\top,\qquad C=(mI-J/2)^{-1}.
 \end{aligned}
$$
在每个点的高斯向量上重复 $m$ 个平方模槽，计入完成平方后的均值。$F$ 为所有槽模平方的乘积期望，$F_D$ 只去掉槽集 $D$。对每条互异槽的路 $\eta=(a_1,\ldots,a_n)$，记 $x_j$ 为第 $j$ 枚槽的位置。考虑紧集
$$
     \mathcal D=\operatorname{conv}
       \left\{\tfrac{1+e^{\mathrm i\theta}}2\,u u^\top:
                      u\in\mathbb R^N,\ |u|=1,\ 0\le\theta\le2\pi\right\}.
$$
对 $D_z\in\mathcal D$ 置
$$
              Q_{ij}(D)=\sum_z H_{iz}D_z H_{jz}^{\top}.
$$
使用 Hilbert–Schmidt 范数。每个 $\|Q_{ij}(D)\|\le C_{ij}$，因为 $H$ 的块算子范数按幂级数至多为 $(mI-J/2)^{-1/2}$ 的相应元素。

在[高斯槽估计 (3)](../../continuity/real-wick.md#由实高斯回到球面)中，每条槽路的系数可以再乘
$$
         r_m(\eta)=\max_{D_z\in\mathcal D}
               \prod_{j=1}^{n-1}\frac{\|Q_{x_j x_{j+1}}(D)\|}{C_{x_j x_{j+1}}}.
                                                                    \tag{3}
$$
零权路略去。具体说，按 $\mathbf X$ 单位，逼近图的协方差算子范数上界为
$$
           C_{xy}+
               \sum_{\eta}
              C_{x x_1}\left(\prod_{j=1}^{n-1} C_{x_j x_{j+1}}\right)
                       C_{x_n y}\,\frac{F_{V(\eta)}}{F}\,r_m(\eta),
                                                                    \tag{4}
$$
$V(\eta)$ 是这条路上的槽集。为证，只须回到[两份张量匹配](../../dimer-hit/color-wick.md#两份张量匹配)。在一次随机泛函的实现上，每条槽路的上界原本就是各内边张量的范数之积，乘两枚端点方向的范数和余匹配的范数平方。各内边张量是上述 $Q$，因为第 $z$ 枚独立复高斯对应的同侧收缩为 $(I+\Omega_z)/2$。按[实向量的相位选取](../../continuity/real-wick.md#一个相位)，每一步可以用 $\mathcal D$ 的生成元，逐步平均、再取极限仍在 $\mathcal D$。独立高斯按位置编号，重复槽只重复块行，故同一个 $D_z$ 用在所有内边上。先用 (3) 再对余张量范数平方取期望，仍精确给 $F_{V(\eta)}$。最后，两端高斯均值的方向导数仍用原来的 $G$ 与 $C$ 比较。于是得到 (4)。这一步没有在两份匹配收缩以前逐边换成标量。

## 确定普通步列后计算槽数

将 (4) 中每个 $C$ 用几何级数展开，$C_{xy}$ 单项也计入。得到一条普通步列，并在每次停留 $j$ 放入 $n_j\ge0$ 个有序槽。允许部分乃至全部 $n_j$ 为零。反过来，步列及每次停留的有序槽唯一指定各段几何级数的项。令 $k_i=\#\{j:i_j=i\}$，$r_i=\sum_{j:i_j=i}n_j\le m$，$\alpha=N/2$。在点 $i$ 给槽分配不同编号的数目为 $m!/(m-r_i)!$。每一步有 $J/2$ 的边权，每个停留和插入的每个槽各有因子 $1/m$。

用 $\mathcal Z_m(r)$ 表 $Z(q)$ 在各 $q_i$ 独立、形状 $m-r_i+\alpha$、率 $m$ 的 Gamma 律下的平均。将高斯槽的均值平移复原为实场作用，以极坐标积分，$F_{V(\eta)}/F$ 恰为
$$
       \frac{\mathcal Z_m(r)}{\mathcal Z_m(0)}
                    \prod_i m^{r_i}
                   \frac{\Gamma(m-r_i+\alpha)}{\Gamma(m+\alpha)} .
$$
因此，去掉步列边权和 (3) 后，指定各停留槽数的权正是
$$
     \frac{\mathcal Z_m(r)}{\mathcal Z_m(0)}
       \prod_i m^{-k_i}\,
           \frac{m!\,\Gamma(m-r_i+\alpha)}
                      {(m-r_i)!\,\Gamma(m+\alpha)}.                 \tag{5}
$$
约定没有槽时 (3) 取一。

对固定步列，置 $a_j=n_j/m$，每次停留是步长 $1/m$ 的一维 Riemann 和。所有 $a_j>0$ 且各处 $\sum_{j:i_j=i}a_j<1$ 时，取趋近这一点的格子序列，(5) 除去网格体积后趋于 (1) 中的径向权和配分比。Gamma 比由 Stirling 公式，且因 $\alpha\ge1$，其中每个阶乘与 Gamma 的合并比至多一。$\mathcal Z_m(r)/\mathcal Z_m(0)$ 在固定图上对充分大 $m$ 和全部 $r_i$ 一致有界，因 $Z(q)\le K_0\exp(K_0\sum_i q_i)$，Gamma 有对应的统一高矩，分母趋于 $Z(\mathbf1)>0$。低维边界可以略去。

这里还可以对步数一致截断。固定 $k_i$ 时，第 $i$ 点的格子数为 $\binom{m+k_i}{k_i}$，乘上 $m^{-k_i}$，对 $k_i$ 加任意固定指数权 $D^{k_i}$ 求和等于 $(1-D/m)^{-m-1}$，在充分大 $m$ 一致有界。选 $D$ 大于固定图中所有步列的边权和计数所需的指数，再在各点相乘即可。

## 极限只剩实轴

考察上述任一趋于内点的序列，取 (3) 的最大化矩阵，沿子列使它们在每个位置收敛。对全体 $D$ 一致有
$$
 \begin{aligned}
       Q_{ii}/C_{ii}
            &=D_i-\tfrac1{2m}(B_i D_i+D_i B_i)+O(m^{-2}),\\
       Q_{ij}/C_{ij}
            &=\tfrac12(D_i+D_j)+O(m^{-1})\qquad(J_{ij}>0).
 \end{aligned}
$$
确实 $H_{ii}=m^{-1/2}(I-B_i/(2m)+O(m^{-2}))$，$H_{ij}=J_{ij}I/(4m^{3/2})+O(m^{-5/2})$ 于异点。对应的 $C_{ii}=m^{-1}+O(m^{-3})$，$C_{ij}=J_{ij}/(2m^2)+O(m^{-3})$ 于异点。

若一个访问位置的极限矩阵范数小于一，这一位置的连续同点槽边有 $m T_i+o(m)$ 条，故乘积趋零。否则每个访问位置的极限矩阵都为 $u_i u_i^\top$，$u_i$ 为实单位列。因为 Hilbert 单位球严格凸，$\mathcal D$ 中达到范数一的矩阵只能是生成元中模为一者。对同点边，
$$
   \|Q_{ii}/C_{ii}\|^2
       \le 1-\frac{\|B_i^{1/2}D_i\|^2+\|D_i B_i^{1/2}\|^2}{m}
                                                     +O(m^{-2}).
$$
故所有同点边的乘积上极限至多为 $\exp(-\sum_i T_i u_i^\top B_i u_i)$。内点处每次停留都有槽，每个普通步正好给一次异点槽边，其极限为
$$
          \left\|\tfrac12(u_i u_i^\top+u_j u_j^\top)\right\|
                =\left(\tfrac{1+(u_i\cdot u_j)^2}2\right)^{1/2}.
$$
于是 (3) 的上极限至多为 $\mathcal W_B(\gamma)$。将每个网格值作阶梯函数，用已证的一致上界和步数尾传到积分，再将原协方差传到球面，即得 (2)。
