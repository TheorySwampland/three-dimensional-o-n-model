# 共用终窗时的方向源与余图磁窗密度

**研究推导，待复核。** [同窗的 Beta 乘子](beta.md#加权与独立乘子)允许把每个起点分别换成不同的磁窗，代价是原图的权重可能有符号。把这个乘子的平滑效应用在小球，可让每条桥多给一次负矩，直至逼近整个空间维数。桥数超过 $(N+1)/2$ 时，即使磁高斯假设只给通常的弱收敛，余图向量的密度也在全空间一致收敛。

## 任一组起窗

用[共用终窗](remaining.md#记号与结论)的有限零场铁磁图、实际自旋、$N\ge2$、非负窗 $f,g_1,\ldots,g_k$ 和未归一复腿桥测度 $\Pi_k$。取 $k\ge1$，记 $s_u=\sum u_i s_i,\ z_u=s_u^1+\mathrm i s_u^2,\ M=s_f$，$\sigma_u^2=\mathbb E(s_u^1)^2$，先取 $\sigma_f=1$。在读完所有 $(g_j,f)$ 桥的余图上抽 $f$ 窗磁向量 $Y$，把余图自旋积分也记入 $\Pi_k$。置
$$
     a=N/2,\qquad
     V=\operatorname{Re}\!\left[
          \left(\prod_{j=1}^k z_{g_j}\right)\bar z_f^k
                           \right]/k!,\qquad
        B\sim\operatorname{Beta}(a,k)
$$
且 $B$ 与原图独立。对任一有界 Borel 函数 $h$，
$$
      \boxed{\qquad
         \int h(|Y|^2)\,d\Pi_k
                     =\mathbb E\big[V h(B |M|^2)\big].
                 \qquad}                                            \tag{1}
$$
特别右侧作为 $h$ 的泛函非负。这里未给定整张实际时间表，也未要求 $V$ 自身非负。

先证 $h(x)=x^l$，$l=0,1,\ldots$。取另 $l$ 对共用的磁端。按[指定配对 (2)](remaining.md#剩余磁窗仍有负根乘积)展开再对余图用球面矩，
$$
       \mathbb E\!\left[\Big(\prod_j z_{g_j}\Big)
                                 z_f^l\bar z_f^{k+l}\right]
                 =\frac{(k+l)!}{l!}\int |Y^1+\mathrm iY^2|^{2l}d\Pi_k
                 =\frac{(k+l)!}{(a)_l}\int |Y|^{2l}d\Pi_k .
$$
原图上给定 $M$，$\prod_j z_{g_j}$ 的条件均值是 $z_f^k$ 乘只依赖 $|M|$ 的系数。具体可先对额外独立的共同均匀正交旋转平均。把每个起窗向量分为沿 $M$ 和垂直于 $M$ 的两项。令 $e=e_1+\mathrm i e_2$，垂直项全部与 $e$ 的垂直分量取双线性内积。对固定的垂直起窗表，平均垂直方向后，奇数项为零，$2j$ 项是垂直分量双线性平方的 $j$ 次幂乘一个标量。这先对实 $e$ 由旋转不变性成立，再对复 $e$ 按多项式延拓。该平方为 $-(z_f/|M|)^2$，因为 $e^{\mathsf T}e=0$。这就得到所述形式。原窗非零且有限图绝对连续，$M=0$ 概率为零。

故前式左侧也等于
$$
           \frac{(k+l)!}{(a+k)_l}\,\mathbb E[V |M|^{2l}] .
$$
这是因方向的平面投影平方的 $j$ 次矩为 $j!/(a)_j$。两式相等给 (1) 的所有矩，固定图上的支撑有界，得一般情形。

## 小球、密度与各阶方向源

令 $\gamma=(N-1)/2$。在 $\sigma_f=1$ 下有
$$
  \boxed{\quad
       \int |Y|^{-\delta}d\Pi_k
            \lesssim_{N,k,\delta} \prod_j\sigma_{g_j},
             \qquad 0<\delta<\min(N,k+\gamma).
        \quad}                                                      \tag{2}
$$
事实上按 (1) 取截断再去掉，得到
$$
       \int |Y|^{-\delta}d\Pi_k
         =\frac{\Gamma(a-\delta/2)\Gamma(a+k)}
                {\Gamma(a)\Gamma(a+k-\delta/2)}
                    \mathbb E[V |M|^{-\delta}].
                                                                    \tag{3}
$$
绝对收敛由 $|V|\le |M|^k\prod_j|s_{g_j}|/k!$、[半径负矩](radius.md)、磁高矩和 Hölder 即得。按条件 Jensen，(2) 也给余图上 $f$ 窗单轴方差的 $-\delta/2$ 次矩。这里付各桥端标准差，若要对很小的质量除掉配对权则另有[依赖桥数的归一估计](remaining.md)。

当 $k<N$ 时在 (3) 取 $\delta=k$。恢复任意 $\sigma_f>0$，再用[归一余图的方差上界](remaining.md#记号与结论)，有
$$
 \boxed{\quad
     \mathbb E\operatorname{Re}\!\left[
              \Big(\prod_j z_{g_j}\Big)
                    \left(\frac{\bar z_f}{|s_f|}\right)^k
                                 \right]
           \ \ge\ \frac{k!\,\Gamma(a)\Gamma(a+k/2)}
              {N^{k/2}\Gamma(a-k/2)\Gamma(a+k)}
                       \ \frac{\Pi_k(1)}{\sigma_f^k}.
       \quad}                                                      \tag{4}
$$
若配对质量为零，左侧按 (1)、(3) 为零。特别 $N\ge3$ 时可取二阶方向源，允许两个起点都在同一点而终窗完全避开它。

若 $k>(N+1)/2$，$\Pi_k$ 下 $Y$ 在 $\mathbb R^N$ 的密度为
$$
       p_k(y)=\frac{\Gamma(a+k)}{\pi^a\Gamma(k)}
          \mathbb E\!\left[
                V |M|^{-N}\left(1-\frac{|y|^2}{|M|^2}\right)_+^{k-1}
                    \right] .                                    \tag{5}
$$
把 (1) 的乘子密度从平方半径换回向量，使用余图混合律的旋转不变性即可。阈值使 $k-N>-\gamma$，故右侧为连续函数，处处非负，且按 (2) 的同一 Hölder 证明有 $\sup_y p_k(y)\lesssim_{N,k}\prod_j\sigma_{g_j}$。特别小球概率的体积幂可以取到 $N$。同样的公式也适用于 $k\ge2$ 且原图相应负矩另外可积的情形。

## 磁高斯时的局部极限定理

设沿一列上述有限图，$s_f,s_{g_1},\ldots,s_{g_k}$ 在确定标量下联合收敛到中心旋转不变的高斯表，仍取 $\sigma_f=1$，各起窗单轴标准差有界。记 $c_j=\lim \mathbb E s_{g_j}^1 s_f^1$，存在性由磁高矩。则 $k>(N+1)/2$ 时，
$$
   \boxed{\quad
       \sup_{y\in\mathbb R^N}
         \left|p_k(y)-\Big(\prod_j 2c_j\Big)
                           (2\pi)^{-N/2} e^{-|y|^2/2}\right|
                        \longrightarrow 0 .
      \quad}                                                       \tag{6}
$$
这只需所列原窗的联合收敛，没有假定余图的密度先验有极限。先用比 $N-k$ 略大的半径负矩及各窗高矩，在 (5) 中删去 $|M|$ 过小或过大及任一起窗向量过大的地方，费用对 $y$ 一致趋零。在剩下的紧区上，相应连续截断后的核随 $y$ 等度连续，并且在确定大球外为零，因此可用弱收敛在 $y$ 上一致取极限。对极限高斯表条件于 $M$，各起点复腿的均值为 $c_j z_f$，剩余中心复腿之间的双线性协方差全为零。故 (1) 右边的半径权变成 $(\prod_j c_j)|M|^{2k}/(a)_k$。用高斯半径的 Gamma 律，乘 $B$ 后得到质量 $\prod_j 2c_j$ 的标准高斯半径平方律，证毕。

例如只取 $f$ 同窗的情形，任何 $k>(N+1)/2$ 都允许在开桥以后的磁窗上再要求 $|Y|\le r$，即使 $r$ 随图列任意快地趋于零，这份未归一质量仍是球体积乘 $(\prod_j2c_j)(2\pi)^{-N/2}+o(1)$。这里误差在乘球体积以前取。三维最近邻模型在周期磁化率端点 $\beta_*$ 使用 W 时可先取有限偶周期图的对角列。没有识别其它温度阈值，(6) 本身也没有排除 W。
