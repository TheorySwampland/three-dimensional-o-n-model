# 原格横向频带与无限细柱的对数界

**研究推导，待复核。** 取[无限细柱](line.md)的三维自由 XY 原格。下面保留镜面切口的实际格数，从而把定性结果改为一个明确速率。令 $D_r$ 为横向半径 $r$ 的无限坐标圆柱，$m=\lceil 2r+2\rceil$。取任一支撑在 $D_r$ 内、$L^2$ 范数至多一的真自旋读数 $H$，以 $\nu$ 表其横向**双步**平移的谱测度，
$$
        \langle H,\tau_{(2j,2k,0)}H\rangle
                      =\int_{\mathbb T^2} e^{\mathrm i(jp+kq)}
                                                           d\nu(p,q).
$$
频率用 $[-\pi,\pi)$ 代表。对所有 $0<s\le1/m$，
$$
 \boxed{\quad
      \nu\{s\le\max(|p|,|q|)\le2s\}
                          \le \frac{C}{1+\log(1/(ms))}.
 \quad}                                                            \tag{1}
$$
该式只用坐标与对角镜面正性。特别地，对尺度 $R\ge m$ 上任意固定 Schwartz 磁窗多项式 $F_R$，
$$
 \boxed{\quad
     \|E[F_R\mid\mathcal D_r]-E F_R\|_2
                    \le \frac{C_F}{\sqrt{1+\log(R/m)}}.
 \quad}                                                            \tag{2}
$$
还允许把多项式换成任一固定 Schwartz 磁窗的柱指数，常数可依赖其确定参数。不必先取收敛子列。

## 实际切口的谱误差

沿轴向 $a=e_1$ 和横向 $b=e_2$，或沿 $a=e_1+e_2,\ b=e_1-e_2$，写 $u,v$ 为双步平移 $2a,2b$ 的谱变量。相应的谱测度 $\sigma$ 分别为 $\nu$ 或它在 $(p,q)\mapsto(p+q,p-q)$ 下的推前，频率按模 $2\pi$。固定任一 Borel 切频集 $B$，写 $M_B=\sigma(\mathbb T,B)$。对法向对称的集合 $A=-A$，存在非负 Poisson 核混合测度 $\lambda_B$，使
$$
 \left|\sigma(A,B)-\lambda_B(A)\right|
                          \le C m |A| M_B .
                                                                    \tag{3}
$$
这里允许 Poisson 参数为一，即零点的原子。$\lambda_B$ 对所有 $A$ 取同一个测度。

**证明。** 将 $H$ 在切向上投到 $B$。这个操作仍只在法向格带内，因为可用切向平移的线性组合在 $L^2$ 中逼近。再按过零镜面分解为 $h_++h_-$，令 $k_\pm(n)=\langle h_\pm,\tau_{2na}h_\pm\rangle$。投影与反射交换。对于 $A=-A$，跨奇偶项为零，所以
$$
   \sigma(A,B)=\sigma_+(A)+\sigma_-(A),\quad
        M_B=M_++M_-,\quad M_\pm=\|h_\pm\|_2^2,
$$
其中 $\sigma_\pm$ 是 $k_\pm$ 的谱测度。$k_\pm$ 均为实偶函数。由格点反射正性，
$$
          [\pm k_\pm(m+i+j)]_{i,j\ge0}\succeq0,\qquad
          [\pm k_\pm(m+1+i+j)]_{i,j\ge0}\succeq0 .
$$
在第一式用 $\tau_{(m+2i)a}h_\pm$，第二式将 $m$ 增加一。$m$ 的选取确保支撑在正确一侧。照[正核构造半群](line.md#两个斜交镜面的约束)取整数步压缩，第二个矩阵再使这一步为正算子。于是
$$
          \pm k_\pm(m+j)=\int_{[0,1]} t^j\,d\alpha_\pm(t),
                            \qquad \alpha_\pm([0,1])\le M_\pm .
$$
以 $\lambda_\pm$ 表 Fourier 系数为 $\int t^{|n|}\,d\alpha_\pm(t)$ 的 Poisson 混合。记 $du/(2\pi)$ 为圆上均匀概率。则 $\sigma_\pm\mp\lambda_\pm$ 相对均匀概率的密度绝对值至多 $C m M_\pm$。的确，$|n|<m$ 的系数绝对值和至多 $4m M_\pm$，正尾的代价至多
$$
            \int\sum_{j\ge0}(1-t^m)t^j\,d\alpha_\pm(t)
                        \le m M_\pm ,
$$
负尾相同。由于 $\sigma_-,\lambda_-$ 都非负，$\sigma_-$ 本身也有这样的密度界。取 $\lambda_B=\lambda_+$ 得 (3)。

## 先把一个频带向外推，再沿斜方向展开

相同的论证给任一固定 $C_0\ge1$ 的
$$
             A_s=\nu\{s\le|p|\le2s,\ |q|\le C_0s\}
                 \le C_{C_0}/(1+\log(1/(ms))).
                                                                    \tag{4}
$$
以下可设 $ms$ 充分小。取 $T$ 为二幂，$T\ge 16(C_0+1)$，$T\le c(ms)^{-1/2}$。先在第一轴用 (3)。对 $u>0$，参数 $0\le t<1$ 的 Poisson 密度正比于
$$
               \frac{1-t^2}{(1-t)^2+2t(1-\cos u)} .
$$
把 $u\in[s,2s]$ 乘 $T$，密度至少保留 $c/T^2$，而积分长度乘 $T$。可能的零点原子不参与。由 (3) 有
$$
     \nu\{Ts\le|p|\le2Ts,\ |q|\le C_0s\}
               \ge c A_s/T-CmTs\,\nu\{|q|\le C_0s\}.               \tag{5}
$$

此区域在第二组谱坐标中满足
$$
        Ts/2\le|u|,|v|\le3Ts,\qquad |u-v|\le 2C_0s .
$$
没有绕过周期。以长度至多 $s$ 的互离区间 $B$ 分割所需的 $v$ 区间。对每个 $B$，$u$ 仅在长 $O_{C_0}(s)$ 的区间中，可并入其反射区间。第二组的 $\lambda_B$ 离零后的密度关于 $|u|$ 单调不增，故此法向集合的 $\lambda_B$ 质量至多 $C_{C_0}/T$ 乘 $|u|\le Ts/4$ 的质量。再应用 (3)，并按 $B$ 相加，得 (5) 左侧至多
$$
           (C_{C_0}/T+C_{C_0}ms)\,
                 \sigma\{Ts/2\le|v|\le3Ts\} .
$$
这里允许推前的谱中还有其它频率的像。合并即有
$$
       A_s\le C_{C_0}\sigma\{Ts/2\le|v|\le3Ts\}
                       + C_{C_0} m s T^2 .
$$
对允许的二幂 $T$ 相加，第一项的频带重叠次数有界，第二项的和也有界。得到 (4)。交换 $p,q$ 后取并集，得到 (1)。

## 同宏观磁测量配对

设 $F_R$ 已减去均值，取它在同一双步平移下的谱测度 $\zeta$。有统一估计
$$
 \zeta\{\max(|p|,|q|)\le s\}\le C_F R s,\qquad
 \zeta\{\max(|p|,|q|)\ge s\}\le C_F/(Rs)^2 .
                                                                    \tag{6}
$$
第一式只需 $s\le1/R$。沿两横向作边长 $l\asymp1/s$ 的正方形平均，取固定比例充分小，平均的 Fourier 乘子在该低频方块内绝对值至少 $1/2$。由[全 Schwartz 聚簇](../../os/field.md#全-schwartz-聚簇)，平均后平方均值至多
$$
             C_F l^{-2}\sum_{|u|_\infty\le l}
                                (1+|u|_\infty/R)^{-1}\le C_F R/l .
$$
每份磁多项式展开的任意非零协方差至少有一条跨边。固定柱指数用 Taylor 和逐阶算，$k$ 阶与 $l'$ 阶的一次跨组上界给 $C^{k+l'}(k+l'-1)!!$，除以 $k!l'!$ 后总和有限。第二式用双步平移差的二阶范数 $O_F(R^{-1})$，因 Schwartz 测试的一步差有同样代价，高矩一致有界。谱定理给 (6)。

频率零点对 $\zeta$ 无质量。将其余划分为 $s=2^j/R$ 的二幂壳。由谱投影 Cauchy–Schwarz，
$$
 |\langle H,F_R\rangle|
    \le C_F \sum_{2^j\le\pi R}
       \frac{\min(2^{j/2},2^{-j})}
                         {\sqrt{1+\log_+(R/(m2^j))}} .
$$
$ms>1$ 之处使用 $\nu$ 的总质量界。按 $2^j\le\sqrt{R/m}$ 与其余两组求和即有 (2)。如果柱心平移，将 $F_R$ 作反向平移，$\zeta$ 不改。对单位球取上确界即得真实条件期望的结论。

这里 (1) 与 (6) 只选了同一个双步平移的谱基，允许第一步有移频；没有在低频区把其它格上的成分直接丢掉。沿同一原格序列给微观读数和宏观探针同时改变时，只要后一端的谱仍满足 (6)，也有 (2)。
