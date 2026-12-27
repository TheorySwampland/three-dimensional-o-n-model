# 分离记录相对平移的指数得分

**原格与连续极限定理，研究推导待复核。** 三维最近邻自由 XY，$\beta_\chi$，使用[标准柱曲率 H](../column/history.md)和[整层联合谱锥](../../ward/flux/cone.md#联合谱的下界)，不要求 W。加强[正隙平移 (2)](plane.md#任意联合事件的移动)与[位移 Fisher 信息](../locality/fisher.md)。关键是在空隙中同时估计正向和反向的熵耗散。切向导数用一枚带相位的平方根计算。

## 结论

取任一磁场聚点。一侧记录 $A$ 支在直径至多 $R$ 的有界区域内，另一侧记录 $B$ 可读整个坐标半空间。两侧有法向空隙 $d>0$。各自可读所在区域内全部磁记录，也可先各作任意固定私有处理。用相同本地坐标把 $B$ 相对 $A$ 平移 $z$，正的法向分量使空隙增大，记联合律为 $\mu_z$。允许在两侧记录上再作一个共同的、不随位移变化的观测。令
$$
             K_d=(1+R/d)^2 .
$$
对于任意联合测试 $0\le f\le1$，$p(z)=\mu_z(f)$，在 $z=0$ 有
$$
 \boxed{\qquad
           d\,|\nabla p|\le C p\big(K_d+\log(1/p)\big).
       \qquad}                                                      \tag{1}
$$
右侧在 $p=0$ 取零。可在每个有正隙的位置重置原点和 $d$。只须给 $A$ 一侧放入直径 $R$ 的盒，常数不随 $B$ 的长度或两侧读数的精度增加。

特别以 $S_z=d(\nabla_z\mu_z)/d\mu_z$ 表位移得分，在当前空隙为 $d$ 时
$$
 \boxed{\quad
       E_{\mu_z}\exp\{c d|S_z|\}\le e^{C K_d},\qquad
                    \|d S_z\|_{p,\mu_z}\le C(K_d+p),\quad p\ge1 .
       \quad}                                                       \tag{2}
$$
当 $|z|\le d/4$，$\theta=\exp(-C|z|/d)$ 时，
$$
 \begin{aligned}
        \mu_z(f)&\le e^{C(1-\theta)K_d}\mu_0(f)^\theta,\\
        \mu_0(f)&\le e^{C(1-\theta)K_d}\mu_z(f)^\theta .
 \end{aligned}                                                      \tag{3}
$$
故两向的密度比在相应参考律下均有每个 $1<p<1/(1-\theta)$ 阶的矩。该比较针对**相对平移后的真实联合律**。即使 $R/d$ 固定，也不能直接把其中一端换成独立样本并保留同一指数。

下面的原格版本也允许两端各自随格距变化。若以格点数 $n\to\infty$ 作长度单位，固定物理 $R,d$，则 $\mu_z$ 在任一共同弱极限上享有 (1)–(3)，只须在连续参数处用同一组平移的格点近似。也可对任意变化的有界联合测试直接提取平移曲线的局部一致极限，用 (1) 与 (3) 的测试形式。连续极限中的数值常数可取与几何无关。此处先固定几何再送格距；没有将极限中的对数导数界直接用作任意极小原格事件的一格比值上界。

## 一张整面上的端向量

先在原格。取 $A$ 所在侧为负半侧。距 $A$ 约 $nd/3$、余隙约 $2nd/3$ 处取整面 $H$。$T$ 为整层一步转移，$\pi$ 为真实整层律，$U$ 为任一切向单位格移算子。由[整层 Markov 性](../../ising-ii/plane.md)、反射正性和[谱锥 (1)](../../ward/flux/cone.md#联合谱的下界)，$T$ 是保序、自伴、正半定的 Markov 压缩，$U$ 与它交换。若 $(e^{-E},e^{i\vartheta})$ 是联合谱参数，$|\vartheta|\le\pi$，则
$$
     |\vartheta|\le C(1-e^{-E}),\qquad
         |\operatorname{Im}\langle h,Uh\rangle|
                            \le C\langle h,(I-T)h\rangle.           \tag{4}
$$
零谱处用平凡上界。整层空间正是时间零乘子在反射空间中的闭像，整层的整数步配对和相应谱支撑由整层分隔得到。

取 $A$ 的一份切图参考 $q$，令 $\rho=q\otimes\pi$，有非负函数 $u=u(a,h)$ 满足
$$
   \Pr(A\in da\mid H=h)=u(a,h)q(da),\qquad
      \int u\,d\rho=1,\qquad
      \int u^2\,d\rho\le e^{C K_d}.                                \tag{5}
$$
这是[单侧平方积分](../../ising-ii/compact.md#不同参考律之间的分解)。说明形状费用。用厚约 $nd/10$ 的轴向长方体外扩 $A$ 的包围盒，在该盒的边界上删边。穿壁键端点由 $O(K_d)$ 座直径小于 $nd/1000$ 的格盒盖住。对这些片分别接线，由[接线分片](../../lee/series.md#串联与分片)和 H，每片到整组 $A$ 或 $H$ 的费用有固定上盖，因间隙仍是 $nd$ 的固定正比例。用[两侧分片的删边支配](../../ising-ii/annulus/twist.md#任意记录与删边集合)，$A,H$ 联合律相对切图两边缘积的密度至多 $e^{C K_d}$。以 $\pi$ 取代切图的面边缘后，(5) 正是上述单侧平方积分。若 $A$ 有不规则支撑，只用它的包围盒，法向投影不增。私有通道保持上界。

给定 $B$ 起始整层的值 $h$，按半空间真实核补这一侧，对 $f(a,B)$ 积分，得 $0\le v(a,h)\le1$。额外的共同随机处理可先纳入 $f$。把 $T,U$ 延拓为只作用 $h$ 槽，则原格联合均值在整层间隔 $m$ 及切向位移 $j$ 时为
$$
                 \langle u,T^m U^j v\rangle_\rho,\qquad
                          m/n\sim 2d/3
$$
在所取基点成立。内积用复空间，第一槽共轭。

## 双向的耗散

置 $L=T-I$，$P_s=e^{sL}$。这是将实际转移的步数取为均值 $s$ 的 Poisson 数。先假设 $u,v$ 皆在两个正数之间且 $\int u\,d\rho=1$、$0<v\le1$。记
$$
     U_s=P_s u,\qquad V_s=P_{t-s}v,\qquad
     p=\langle U_s,V_s\rangle_\rho,\qquad 0\le s\le t .
$$
$U_s$ 是函数，与切向格移 $U$ 区分。$\rho(dx)T(x,dy)$ 是对称的概率测度，仍共用同一 $a$。用 $a_0=U_s(x),a_1=U_s(y),b_0=V_s(x),b_1=V_s(y)$，记
$$
     D(w,z)=w\log(w/z)-w+z,\qquad
         \mathcal E_s=\int \big(b_0D(a_1,a_0)+a_0D(b_1,b_0)\big)
                                         \,\rho(dx)T(x,dy).
$$
自伴性与乘法展开给
$$
 \begin{aligned}
    -\frac{d}{ds}\int V_s U_s\log U_s\,d\rho
                         &=\int b_0D(a_1,a_0)\,\rho(dx)T(x,dy),\\
     \frac{d}{ds}\int U_s V_s\log V_s\,d\rho
                         &=\int a_0D(b_1,b_0)\,\rho(dx)T(x,dy).
 \end{aligned}
$$
因此有
$$
 \boxed{\quad
       \int_0^t\mathcal E_s\,ds
                    \le p\left(\log\int u^2\,d\rho+3\log(1/p)\right).
        \quad}                                                      \tag{6}
$$
确实 $\int V_0 u\log u\le p\log(\int u^2/p)$，用权 $V_0u/p$ 和 Jensen。$\int U_t v\log v\le0$。两个减项各至少 $p\log p$，因为 $\int v\le1$ 且 $\int u=1$，分别用 $v\,d\rho$ 及 $u\,d\rho$ 计算。

四个非负数满足
$$
 \begin{aligned}
     |a_1-a_0||b_1-b_0|
       &\le (a_0+a_1)(\sqrt{b_1}-\sqrt{b_0})^2
                   +(b_0+b_1)(\sqrt{a_1}-\sqrt{a_0})^2\\
       &\le \sum_{i=0,1}
                    \big(a_i D(b_{1-i},b_i)+b_i D(a_{1-i},a_i)\big).
 \end{aligned}                                                      \tag{7}
$$
用平方根分解、两项几何平均和 $D(w,z)\ge(\sqrt w-\sqrt z)^2$ 即得。对法向导数有
$$
   |\partial_t\langle u,P_t v\rangle|
               =|\langle U_s,L V_s\rangle|\le\mathcal E_s .
$$
对 $s$ 积分用 (6)。去掉有界性和正下界时可先把 $u$ 截到 $[1/M,M]$ 并重新归一，$v$ 改为 $v\vee M^{-1}$，在二阶送极限。导数也按算子范数上盖传递。法向的这个 Poisson 时间估计在每个原格上直接成立。

## 切向的相位

取
$$
          \psi_s=U_s^{1/2+\mathrm i}V_s^{1/2-\mathrm i}.
$$
因为 $|w^{1/2\pm\mathrm i}-z^{1/2\pm\mathrm i}|
\le \sqrt5|\sqrt w-\sqrt z|$，逐项用 (7) 得
$$
            \langle\psi_s,(I-T)\psi_s\rangle\le C\mathcal E_s .
$$
故由 (4)，$|\operatorname{Im}\langle\psi_s,U\psi_s\rangle|\le C\mathcal E_s$。这条式子中的常数不依赖截断。要提取切向导数，先对固定 $M$ 作上段的截断，$t\asymp nd$，只取 $t/3\le s\le2t/3$。由谱锥，
$$
      \|(U-I)P_s\|_{2\to2}\le C/s,\qquad
          \|(U+U^*-2I)P_s\|_{2\to2}\le C/s^2 .
$$
在 $U_s,V_s$ 的共同正紧区间内作一阶 Taylor 展开，二阶余项的积分至多 $C_M/t^2$，因为两个切向差分的二阶范数均为 $O_M(1/t)$。于是
$$
 \begin{aligned}
    \operatorname{Im}\langle\psi_s,U\psi_s\rangle
        &=\int\big(V_s (U-I)U_s-U_s(U-I)V_s\big)d\rho+O_M(t^{-2})\\
        &=\langle v,(U-U^*)P_t u\rangle+O_M(t^{-2}).
 \end{aligned}
$$
第一式恰用相位 $\log U_s-\log V_s$。一阶主项与 $s$ 无关。取实函数，按所取余量的中三分之一作平均，(6) 及中心差分与一步差分的比较给
$$
  t|\langle u,(U-I)P_t v\rangle|
        \le C p\left(\log\int u^2\,d\rho+3\log(1/p)\right)
                                            +C_M/t.                \tag{8}
$$
切向任意已有整数位移可先并入 $v$，上界不变。对 $M$ 的依赖只在消失的格距误差中。

## 传回真实步数

记 $A=1-\lambda$，$0\le\lambda\le1$ 是 $T$ 的谱参数。对 $m\ge1$，
$$
 \begin{aligned}
   |e^{-m A}-\lambda^m|&\le C m A^2 e^{-c m A},\\
   \|P_m-T^m\|_{2\to2}&\le C/m,\\
   \|(U-I)(P_m-T^m)\|_{2\to2}
         +\|(T-I)(P_m-T^m)\|_{2\to2}&\le C/m^2 .
 \end{aligned}
$$
首式在 $A<1/2$ 时展开 $\log(1-A)$，其余直接取指数上盖。末式用 (4)。因此真实一步差分乘 $n$ 与前述 Poisson 时间或切向表达式之差均趋于零，(5) 足够。在 (8) 中先固定 $M$ 送 $n\to\infty$，再放开 $M$。为说明一致性，$u$ 截断后的 $L^1$ 差至多 $C(1+\int u^2)/M$，二阶差未必一致趋零。对切向导数的误差可先比较两条**未求导**的平移曲线。它们的差由这一阶差及 $v$ 的一致误差上盖，而两条曲线各有一致的二阶差分上界 $C_{d,R}n^{-2}$，由 (4)、(5) 的谱估计得到。取固定小步长的差商，再缩小步长，得一阶缩放格差的误差上极限随 $M$ 趋零。法向也可作同样处理。

每个固定几何内，所有有限阶缩放格差有一致上界，仍由 (4)、(5) 和共同谱演算。故任取平移曲线的局部一致子列极限，一阶缩放格差都收敛到该曲线的导数。具体可先在单个坐标方向取折线插值，二阶缩放界给导数等度连续到一格误差，离散望远镜和确定极限。混合二阶差分给各方向的共同紧性。由 $m/n\sim2d/3$、(5)–(8) 得 (1)。在连续磁场上，可先取有界连续磁窗柱测试，按[真实位移的共同解析界](../locality/fisher.md#带一份自由参照的解析密度)的方式传递。对 $R/d$ 大时，直接使用本页 (5) 的固定几何常数，同样得到以 $\pi\otimes q$ 的某个共同极限为参考的强二阶解析密度。固定参考可先只在一套生成开集记录的可数有界紧化磁窗上以紧性取得，实值联合律由磁窗弱收敛确定。对任意弱极限记录，若只取共同的标量测试极限，也可用下一段的总变差论证。

为说明从连续测试到任意有界可测联合测试的一致传递，局部二阶缩放格差上界与测试上确界成正比。送到极限后，平移曲线作为有限测度在总变差范数下的一阶差商为 Cauchy。确实两份步长 $h,k$ 的一阶差商差对任意连续单位球测试至多 $C_{d,R}(|h|+|k|)$，故对有限 Radon 测度也有相同的范数界。导数即有限有号测度，(1) 用当前概率与导数总变差之和下的一阶逼近传递。对可数生成的磁记录可在紧乘积空间计算，再用可测映射推前。

## 得分和相邻位置

由 (1)，导数测度绝对连续。在每个坐标方向分别以得分大于 $s/d$ 或小于 $-s/d$ 的事件作测试，有
$$
              \mu_z\{d|S_z|>s\}\le C\exp(C K_d-cs).
$$
积分并在 $s\asymp K_d$ 以前用一，得 (2)。沿线段对 (1) 作 Grönwall 比较，用 $3d/4$ 作间隙下界，即得 (3)。零概率测试可先换成 $(f+\epsilon)/(1+\epsilon)$ 再送极限。对密度比 $D=d\mu_z/d\mu_0$，在 $\{D\ge t\}$ 上使用 (3)，有
$$
                  \mu_0\{D\ge t\}\le e^{C K_d} t^{-1/(1-\theta)} .
$$
故得到上述双向矩。

最后在[球对远半空间](../locality/fisher.md#一处真磁记录相对远半空间移动的-fisher-信息)的几何下，$K_d$ 有绝对上界。把该文 (1) 和本页 (2) 合并，取 $b>1$ 为原 Fisher 幂。则每个固定 $p\ge2$ 有
$$
                   E_{\mu_z}|d S_z|^p
       \le C_p (R/d)^b\big(1+\log(d/R)\big)^{p-2}
                                   \qquad(d\ge 40R).
$$
在 $C_p\log(d/R)$ 截断，低处用二阶矩，高处用指数尾即可。这里不必沿位移参数平均。尚未把相邻位置的指数得分界转为完整独立参考的同类负幂矩。
