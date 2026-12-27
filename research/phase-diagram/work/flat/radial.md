# 共形磁聚点的有限谱带和最低磁层

研究推导，待复核。使用[原表上跨尺度的一荷、二荷接线 (2)](../enhancement/shoal.md#结论)和[磁柱集中 (1)](average.md#磁柱与局部代价)。只取一条已给共形磁矩 M 的实现列，实分量二点归一为 $|x-y|^{-2\Delta}$。$\Delta\in(1/2,3/4)$ 来自相对幂。以下不预设全格距收敛。按[球反演的径向约定](../../../ising-to-o-n/work/xy-cft/stress/fusion.md#只假定共形子列时)，记 $D$ 为磁词径向能量，$\mathscr D_t$ 为位置缩到 $t$ 倍并乘磁权的操作，$0<t<1$ 时在单位球的准备上为 $t^D$。径向范数至多为普通二阶范数，由反演及 Cauchy。各内部荷子空间指整个 $SO(2)$ 作用。

## 结论

对某个固定 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
  \log\dim\mathbf1_{\{D\le L\}}\mathcal H_{\rm rad}
        &\lesssim 1+L^{2/3},\\
  \sigma(D|_{\rm even,\ \Omega^\perp})&
                                   \subset[2\Delta+\epsilon,\infty),\\
  \sigma(D|_{\rm odd})\cap[0,\Delta+\epsilon)&=\{\Delta\},\qquad
        \mathbf1_{\{D=\Delta\}}\mathcal H_{\rm rad}
        =\operatorname{span}\{[\Phi^1(0)],[\Phi^2(0)]\}.
 \end{aligned}}                                                     \tag{1}
$$
奇偶取内部同时反号。只须有共形和[原表角图](../passage/scale.md#结论)的输入，不要求应力预先存在或任一条磁聚点的全磁分隔。

## 先在一张表取外幂

先令 $b=256$。对单位开球内的固定磁柱多项式 $F_i$ 和极远处的 $G_j$，取任意固定 $k,n$，先在格点读 $\mathscr D_{b^{-n}}F_i$ 和 $G_j$。由[端点、环转移和外幂 (4)–(5)](../../../ising-to-o-n/work/xy-cft/smoothing/visible.md#在格点取外幂)，给定合格表后，切口处作角读数的有权转移，得到
$$
      \left|\det\left(E_{P_a}[(\mathscr D_{b^{-n}} F_i)_{\rm 格}
                                                    (G_j)_{\rm 格}]
                                      \right)_{i,j\le k}\right|
       \le C_{F,G,k}(a)\left(\frac{C^k}{\sqrt{k!}}\right)^n .
$$
这里的实际计算只含最近邻马氏性质和固定比例补边。每个环的两个密度 $u_i,v_i$ 对原条件边缘 $p_i$ 有 $\int u_i v_i\,dp_i\le C$，相邻环核由 $C u_i v_{i+1}$ 上盖，故在两环相应权下 Hilbert–Schmidt 范数一致有界。$C$ 只读[原表分片上盖](reverse.md#领口内归一)。端点常数另含各端在相应删弱图中的一阶绝对矩乘积。

对每个固定 $k,n$，取一列使全部 $k^2$ 个矩阵元趋于共形磁场值的表，同时端点代价上盖为不读 $n$ 的 $C_{F,G,k}$。这是因为[磁柱集中](average.md#磁柱与局部代价)给第一项，给定表后的普通角矩可用增边和绝对窗上盖，取表均值后由磁窗 Wick 上盖及精确伸缩，所需一阶代价在格距极限的上极限不读 $n$。对有限批端点用 Markov 即可。此处先固定 $n$ 个环，再送格距，故任一环的角比较均只在给定比例使用。由此取得真实磁场的外幂上盖。再取 $G_j=\mathscr D_c\Theta F_j$，$\Theta$ 为单位球反演，$c$ 固定足够大，窗可避开原点以保留紧支。按[磁场径向行列式](../../../ising-to-o-n/work/xy-cft/stress/volume.md#一个反演后的行列式)，令 $n\to\infty$ 给 $\dim\mathbf1_{\{D\le L\}}\lesssim b^{2L}$。同处的薄环论证只需将单次分片数改成 $O(\eta^{-2})$，在 $b=1+\eta$ 上得 $\log\dim\lesssim \eta^{-2}+\eta L$。优化即得 (1) 首行。原格的半径场从未被添加到极限磁 Hilbert 空间。

## 反号偶的严格幂

取单位球内任意有界连续磁柱，中心化并作内部反号偶投影，记为 $F$。其外反演 $\Theta F$ 的支撑可选离单位球有正距。把内端收至 $t$ 倍，在原格取内盒半径 $\asymp tN$ 和外壳半径 $\asymp N$，$N$ 是单位长度的格步数。先固定 $t$，然后 $N\to\infty$。由[真磁窗的整表消失](average.md#磁柱与局部代价)，固定表角协方差依概率趋向原磁配对。用[共同反号商 (1)](../../../ising-to-o-n/work/xy-cft/screen/even.md#用二荷接线控制任意大小真盒的共同反号商)及[完整两阶接线](../enhancement/shoal.md#结论)，如[局部代价 (2)](average.md#磁柱与局部代价)的证明，前者至多
$$
       C\|F\|_\infty^2\, b_N/b_{\lfloor tN\rfloor}
          \lesssim \|F\|_\infty^2 t^\delta g_N/g_{\lfloor tN\rfloor}.
$$
普通二点之比趋向 $t^{2\Delta}$，由真分离二点不带接触的收敛（也可用[位置比较](../enhancement/interior.md#空间位置)和邻近轴小窗夹逼）。故 $\langle[F],t^D[F]\rangle\lesssim_F t^{2\Delta+\delta}$。谱定理及稠密性给 (1) 次行。

## 最低一荷重数

先限于内部荷 $+1$。取两个单位球内有界连续磁柱作荷投影，得 $F_1,F_2$。在上段同一对切面之间考察
$$
      A_{ij}(t)=E[(\mathscr D_tF_i)\Theta F_j]
                          =\langle[F_j],t^D[F_i]\rangle .
$$
反演含复共轭。角图上外端读数先在外切面取条件均值，由马氏性不改任何矩阵元。两端的角读数仍有指定荷且一致有界。[首荷单积 (2)、(5)、(7)](../../../ising-to-o-n/work/xy-cft/report/wire.md#任意模板与两端接线)把给定表后的矩阵写成一只秩至多一的积加误差。积的每项为 $O_F(\tau_1)$，误差每项为 $O_F(\tau_2/\tau_1)$。因 $\tau_2\le\tau_1^2$，行列式为 $O_F(\tau_2)$。先取一张表同时逼近四个矩阵元，再送格距，故
$$
                 |A_{ij}(t)|\lesssim_F t^\Delta,\qquad
                 |\det A(t)|\lesssim_F t^{2\Delta+\delta}.
$$
第一式给 $D\ge\Delta$。若 $[\Delta,\Delta+\delta/3]$ 内秩至少为二，可选两柱使该层 Gram 行列式严格正，第二式与谱下界矛盾。荷 $-1$ 取共轭即可。任一奇荷 $|j|\ge3$ 直接用[角模板谐波界](../../../ising-to-o-n/work/xy-cft/report/wire.md#正交固定只计二荷) $\tau_{|j|}\le\tau_1^{|j|}$，给下界 $3\Delta$。各荷的有界磁柱投影从普通二阶逼近取稠密集即可。

最后，原点磁腿由小正窗近似在径向范数下存在，因一腿与反演后的一腿在球心附近的配对核光滑且对角非零。两种荷各给一个非零能量 $\Delta$ 的向量，伸缩关系由定义即得。这证完 (1)。特别是表依赖的首荷因子无需独自有极限，重数结论只读四项真配对。
