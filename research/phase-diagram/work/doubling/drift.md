# 自环记录上全部递减测试的障碍

研究推导，待复核。接[标量的自环比较](self.md)。取三维最近邻偶周期，$N\ge3$，逆温 $\beta$，用 $\nu=\nu_0^c$ 表示把横向配对数与自环数在各点相加后的零场记录律，记录仍记为 $v$。因此给定 $v$ 后的标量先验是 $\mu_{N+2v_i,c}$。保留自环数与横向配对数的分别读数不会改变条件标量模型。

记 $u_i=X_i^2,\ p_i=\langle u_i\rangle_{v,0}$，$Q_X=\beta U_X-\lambda R_X$，$J_c(v)=\langle Q_X\rangle_{v,0}/V$，$g$ 为原无场最近邻点积。先允许 $\lambda$ 为任意正常数。

## 一个充分比较及其限制

设 $T_i(v)$ 是在 $v$ 的零场标量模型中可逐点支付的系数，即对全部坐标单项式 $F$ 都有
$$
             L_i(F)\ge T_i(v)\operatorname{Cov}_{v,0}(F,u_i),
                                                                    \tag{1}
$$
其中 $L_i$ 指缩放导数。也可要求在任意非负标量场下成立。按[自环的先验比较](self.md#一维先验的统一界)，取 $c$ 充分大时，可令 $T_i\ge\lambda$。考虑对所有有界递减实函数 $f(v)$ 的要求
$$
 \boxed{\quad
     V\operatorname{Cov}_{\nu}(J_c,f)
       +\nu\sum_i (T_i-\lambda)(1-p_i)
                             [f(v)-f(v+\mathbf e_i)]\ge0 .
       \quad}                                                       \tag{2}
$$
这里 $\mathbf e_i$ 表示该点的一次增访。若只对[有场密度比 (2)](balance.md#一份固定环境上的响应)
$f=d\nu_h^c/d\nu_0^c$ 成立，就已能在 $\lambda=\lambda_h$ 时推出
$$
                     \beta\partial_\beta P/N+hM/2\ge0 .
$$
确实，增访把标量先验另乘 $1-u_i$ 再归一，所以
$$
          (1-p_i)[f(v)-f(v+\mathbf e_i)]
                  = f(v)[\langle u_i\rangle_{v,h}-p_i]\ge0 .
$$
在[真实温度恒等式 (4)](balance.md#真实温度和环境变化)里，保持 $v$ 时的条件增压导数至少为
$$
     \frac1V\sum_i(T_i-\lambda)(\langle u_i\rangle_{v,h}-p_i).
$$
直接在零场下取 (1) 的非负级数组合 $F=\exp(h\sum X_j)$，对各点求和并除以 $F$ 的标量期望即得。故 (2) 给出所述充分性。

但是，若在固定有限图上沿某列 $c\to\infty$ 有 (1)、(2) 对全部上述测试成立，则必有
$$
                        \boxed{\qquad \lambda\le N/2+3\beta g .\qquad}  \tag{3}
$$
特别地，通过对 $v\to v+\mathbf e_i$ 作散度分解，若希望每条边的负部都只用 (2) 所列费用支付，也有此限制。下文给出三、四分量候选重入分支上的严格冲突。这个障碍没有否定对实际有场密度比本身的比较。

## 可支付系数的极限

即使只在 (1) 中取 $F=u_i$，也有
$$
      T_i\le \frac{p_i+\frac{\beta}{2}\sum_{j\sim i}
                        \operatorname{Cov}_{v,0}(u_i,X_i X_j)}
                      {\operatorname{Var}_{v,0}(u_i)}
                  =\frac{p_i}{\operatorname{Var}_{v,0}(u_i)}+O(1).
                                                                    \tag{4}
$$
余项只用一处更新。固定 $u_i$，对其它自旋积分，包含星的权为 $\cosh(\sqrt{u_i}H)$，$H=\beta\sum_{j\sim i}X_j$。对应的 $X_i X_j$ 分子用 $X_j\sqrt{u_i}\sinh(\sqrt{u_i}H)$ 代替。因 $H$ 有界，二者及其关于 $u_i$ 的导数有一致上界，分母至少一。故该条件均值的 Lipschitz 常数一致有界，用两份标量副本即得余项。

一点边缘相对于 $\mathrm{Beta}(1/2,(N-1)/2+v_i)$ 有因子 $e^{cu_i}G(u_i)$，其中 $G$ 是上段的平均双曲余弦。$1\le G\le C$ 且前两阶导数一致有界。置 $u,u'$ 为该边缘的独立样本，记
$$
                 \rho=\frac{\mathbb E[(u-u')^2(u+u')]}
                                  {\mathbb E[(u-u')^2]}\in[0,2].
$$
用 $u(1-u)(u-p_i)$ 在该边缘分部，
$$
   \frac{p_i(1-p_i)}{\operatorname{Var}_{v,0}(u_i)}
             =N/2+v_i+1-c+c\rho+O(1).                               \tag{5}
$$
这里 $u(1-u)(\log G)'$ 的协方差按同一 Lipschitz 比较处理。

在一次原零场样本上，给每点用速率 $1-u_i$ 的 Poisson 过程增加自环，则几乎处处 $v_i/c\to1-u_i$，右边的 $u_i$ 取该原样本，几乎处处在 $(0,1)$ 内。此时 (5) 中的 $\rho\to2u_i$。确实两份边缘再乘 $(u-u')^2$ 的律仍在两份坐标都趋向 $u_i$ 的地方集中，因为
$x+(1-u_i)\log(1-x)$ 在 $u_i$ 有唯一最大点，参见[加多项式权后的集中性](self.md#一维先验的统一界)。因此 (4) 右边乘 $(1-p_i)/c$ 趋于原样本的 $u_i$，并由 (5) 仍至多为 $C(1+v_i/c)$。

## 递减指数测试

取固定 $t>0$，置
$$
             f(v)=-\exp[-tV+(t/c)\sum_i v_i].
$$
对 (2) 可先截断再取极限，并把 $T_i$ 放大为 (4) 的右边。因 (5) 及固定有限图的全部指数矩，此操作合法。确实原横向总次数加指数权等于只提高横向耦合，额外自环有界速率；故对 $c\ge1$，$\sum v_i/c$ 的每个固定指数矩也一致有界。

写 $R_X=\sum u_i$，在上述耦合下 $f(v)\to -e^{-tR_X}$。左侧第一项可直接用原 $Q_X$ 与 $f(v)$ 作协方差，第二项用 (4)–(5) 及 $c(e^{t/c}-1)\to t$，得到必要条件
$$
        \operatorname{Cov}_0(Q_X,e^{-tR_X})\le
                                  t\langle R_X e^{-tR_X}\rangle_0 .
$$
两边除以 $\langle e^{-tR_X}\rangle_0$。在固定有限图送 $t\to\infty$，倾斜后 $\sqrt t\,X_i$ 的联合律收敛到密度正比于 $\exp(-\sum x_i^2)$ 的高斯，且二阶矩收敛。直接固定所有横向单位方向后用变元代换和支配收敛即可，$N\ge3$ 时单点坐标密度有界。故倾斜后 $Q_X$ 均值趋零，$tR_X$ 均值趋于 $V/2$。由 $\langle Q_X\rangle_0=V(3\beta g-\lambda)/N$ 得 (3)。

## 三、四分量的严格冲突

设 $b$ 是假定存在的有序分支有限右端。以 $g(\beta)$ 记周期极限的最近邻点积。在分支上 $g(\beta)\le g(b)\le0.3406$，由压强凸性和[球形上界](../erosion/spherical.md)得到；又[候选温区](balance.md#真实温度和环境变化)给三分量 $b<0.730$，四分量 $b<0.982$。在分支中固定 $\beta$，取 $\lambda=d/A$ 为[开迹步数和时间的比值](profile.md#结论)，则
$$
                         \lambda>N/2+3\beta g(\beta).               \tag{6}
$$
三分量只需 $\lambda\ge N/2+1$。四分量在 $\beta\le0.95$ 也一样。两处下界来自[闭环的长度矩 (2)](../../../ising-to-o-n/work/phase-diagram/loop.md#无色闭环)。

补四分量高端的一点余量。在齐场 $0<h\le1$ 的周期图中，记 $e_2$ 为[根荷的额外次数](charge.md#逐阶比较)，端点取场点。在 $z_i^2$ 插入的非负配对图中令 $l_j$ 为接触 $j$ 的物理边和场腿总数，不含这两枚额外标签，故 $\mathbb E l_i=2+e_2$。沿任一邻边 $ij$ 另插一条独立二步闭环，权比为
$$
                 \frac{N\beta^2}{2(N+2+l_i)(N+l_j)} .
$$
按已标记的二步环求和时等式成立，来自两边副本的阶乘和两端配对分母，见[二步环插入](../../../ising-to-o-n/work/phase-diagram/pair.md#二插入恒等式与单点导数)。在根处能删去的这种环至多 $(l_i-2)/2$，因为两枚同号标签各要一枚半边，不能互相接通。故由联合凸性
$$
            e_2\ge\frac{6N\beta^2}{(N+4+e_2)(N+\max_{j\sim i}\mathbb E l_j)} .
$$
还有 $\mathbb E l_j\le6N(1+\beta)+h+2$。事实上整体转动给
$\langle z_i^2\rangle_h=\sum_l h_l\langle X_iY_i Y_l\rangle_h$，允许任意非负场和键。逐项比较幂级数即可用右边正的坐标展开计数。给定坐标绝对值及各色副本奇偶，每个数是参数至多 $\beta$ 或 $h$ 的条件 Poisson，均值至多为参数加一，额外的 $h_l$ 还可加一。又 $e_2\le e_0\le6\beta+h$。代入 $N=4,\ 0.95\le\beta\le0.982$ 得 $e_2>0.026$。送周期再撤场，此时 $e_2$ 趋于 $2\lambda-N-2$，故 $\lambda\ge3.013>2+3(0.982)(0.3406)$，证 (6)。

因此在分支上任意固定温度，先取充分小的正场，再取充分大的周期，在实际 $\lambda_h$ 上也有 (6) 的严格方向，与 (3) 矛盾。这只阻止一项对所有递减函数一致、沿任意大自环参数均可实现的证明。不能从中推出实际温度导数的符号。
