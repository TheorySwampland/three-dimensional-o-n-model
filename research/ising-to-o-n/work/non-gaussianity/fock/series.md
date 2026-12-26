# 整盒报告后所有位置矩的共同收敛半径

**研究推导，待复核。** 在[整盒报告的似然正矩](renyi.md)中取 $1<\rho<3/2$。固定有限整数 $N\ge3$，三维最近邻零场，偶周期磁化率端点先取该温度的热力学极限。这里不必留空轴，在读完任意给定精度的所有实坐标以后，仍可对后验全部磁矩取同一份加权平方和。半径不随原报告精度改变。证明把报告精度加倍，只在纯噪声下对密度取一次高斯平滑。

## 结论

仍以 $U$ 表给定盒内所有实色，单位为 $\sqrt2\,s_i/\sqrt{R^3 g_R}$。允许有限步自适应高斯报告 $\mathcal F$，总精度不超过 $T I$，$T\ge1$。$\gamma$ 是同方案下的纯噪声律，$L$ 是实际报告相对 $\gamma$ 的密度。定义
$$
       M_k=\mathbb E[U^{\otimes k}\mid\mathcal F],
       \qquad B_k=L M_k,\qquad
       \|B\|_r^2=\sum_{k\ge0}\frac{r^k}{k!}\|B_k\|_{\rm HS}^2 .
$$
零阶 $M_0=1$。用上标 $\mathrm G$ 表匹配初始协方差的高斯先验在同一报告处的计算。存在只依赖模型和所定盒及纪录常数的 $r,c,C>0$，使得
$$
 \boxed{\quad
       \mathbb E_\gamma\|B\|_r^{1+c/T}
          +\mathbb E_{\rm true}\|M\|_r^{1+c/T}
              \le \exp(C T^\rho) .
       \quad}                                                       \tag{1}
$$
不需要 W。匹配高斯也有这份估计，第二项相应取高斯报告律。若另有 W，则对任意固定 $T$，
$$
 \boxed{\quad
   \mathbb E_\gamma\|B-B^{\rm G}\|_r^{1+c/T}\to0,\qquad
              \|M-M^{\rm G}\|_r\to0
                       \quad\text{依真实报告概率} .
       \quad}                                                       \tag{2}
$$
对总精度满足所给上界的全部方案一致。和[后验每个固定阶的结论](../replica/noise.md#结论)相比，此处在取限前对全部阶求和。只在第一式用未除似然的比较。

给定 $\mathcal F$ 后取两份独立的后验样本 $U',U''$。则
$$
     \mathbb E[e^{r\,U'\cdot U''}\mid\mathcal F]=\|M\|_r^2 .
$$
因此 (1) 给这份条件指数矩的严格高于 $1/2$ 的矩；(2) 给它与高斯后验相应条件指数矩的差依概率趋零。对任意 $\mathcal F$ 可选的矩阵 $D$，$\|D\|_{\rm op}\le r$，在指数里用 $(U')^\top D U''$ 的差也依概率一致趋零。确实取 $k$ 次张量积只付 $r^k$，按两份矩列的加权 Cauchy 即得。实际信号有界；高斯信号在把 $r$ 取得小于初始协方差算子范数的倒数后也有绝对收敛。还可留任意一份可选的实或复场表 $z$，
$$
  \sup_z e^{-|z|^2/(2r)}
       \left|\mathbb E[e^{z\cdot U}\mid\mathcal F]
                    -\mathbb E_{\rm G}[e^{z\cdot U}\mid\mathcal F]\right|
                     \le\|M-M^{\rm G}\|_r .
$$

## 高斯平滑

先做完整报告。设 $L_T$ 为 $\sqrt T U+Z$ 的纯噪声密度，$P$ 为相关系数 $1/\sqrt2$ 的高斯平均。令 $H_k(Z)$ 为标准高斯的 $k$ 阶 Hermite 张量，即 $\exp(z\cdot Z-|z|^2/2)$ 对实 $z$ 在零点的 $k$ 阶导数。则
$$
 \begin{aligned}
      L_T&=P L_{2T},\\
      T^{k/2}B_k(y)
          &=\nabla^k L_T(y)
            =\mathbb E_Z\left[
                  L_{2T}\left((y+Z)/\sqrt2\right)H_k(Z)\right].
 \end{aligned}                                                      \tag{3}
$$
第一式是降低精度。第二式左边对指数似然直接求导，右边用高斯分部积分。也可先固定 $U$，对相同的指数权逐个积分。矩阵和向量的维数在各个 $R$ 固定。

对 $1<p\le2$ 记 $q=p/(p-1)$。任意范数一的确定 $k$ 阶张量 $W$ 有
$$
       \|(W,H_k(Z))\|_{L^q}
            \le(q-1)^{k/2}\sqrt{k!}.
$$
确实二次均值是 $\sqrt{k!}$ 乘 $W$ 的对称部分范数，高斯平均在该次上乘相关系数的 $k$ 次幂，因此由[正向超收缩](../transport/density.md#把分母从匹配高斯换成真报告)得出。对每个 $y$ 先按 $Z$ 作 Hölder，再取 $W$ 的上确界并对 $y$ 积分，得
$$
       \|\,\|B_k\|_{\rm HS}\,\|_{L^p(\gamma)}
            \le \left(\frac{q-1}T\right)^{k/2}\sqrt{k!}
                          \|L_{2T}\|_{L^p(\gamma)} .                 \tag{4}
$$
对两种输入的差同样成立，右边换成密度差。

按[补足总精度](renyi.md#由各组条件密度合成)，自适应方案在纯噪声下的 $B_k$ 是完整报告的 $B_k$ 给定原方案记录后的条件期望。此处用的是未除似然的张量，因为补读后的似然只通过充分统计量出现。换先验时仍用同一条件期望算子，故 (4) 及其差式均保留。

取 $p=1+c_0/T$，其中 $0<c_0\le1$ 足够小，使[正矩及其差](renyi.md#尺度和结论)对 $2T$ 成立。此时 $(q-1)/T=1/c_0$。选 $r<c_0/2$，则
$$
   \mathbb E_\gamma\|B\|_r^p
        \le\sum_{k\ge0} (r/c_0)^{kp/2}
                          \mathbb E_\gamma L_{2T}^p
        \le \exp(C T^\rho),
$$
用了 $p/2\le1$。差式在固定 $T$ 及 W 下相应趋零。匹配高斯的高阶估计只用[匹配高斯密度的正矩](renyi.md#固定精度和匹配高斯)。

## 还原后验

按[反向超收缩](renyi.md#固定精度和匹配高斯)，
$$
         \mathbb E_\gamma L^{-1}
             \le \left(\int L_{4T}^{1/2}\,d\gamma\right)^{-2}
             \le \exp(C T^{1+\rho}).
$$
第二式由 $4T$ 的 $1+c_1/T$ 阶正矩和一次积分为一作 Hölder 插值。首式先对完整报告作，再用条件 Jensen。匹配高斯也一样。

令 $p'=1+c_0/(3T)$，则
$$
 \begin{aligned}
     \mathbb E_{\rm true}\|M\|_r^{p'}
       &=\mathbb E_\gamma \|B\|_r^{p'} L^{1-p'}\\
       &\le (\mathbb E_\gamma\|B\|_r^p)^{p'/p}
            \left(\mathbb E_\gamma L^{-p/2}\right)^{1-p'/p}
         \le \exp(C T^\rho).
 \end{aligned}
$$
这里 $1-p'/p=O(1/T)$，故负矩的费用少一次 $T$。适当减小 $c$ 即得 (1)。

固定 $T$ 时，上述负矩控制两种密度的倒数在纯噪声下紧，且 $L-L_{\rm G}$ 正是零阶的差。对两列分别除去密度，差在纯噪声下依概率趋零。由 $L$ 的正矩传到真实律，即 (2)。从最后一步不能直接给按真实律计的任意高次平均，因而这里只对共同半径的整份差断言概率收敛。
