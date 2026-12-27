# 在任意磁聚点上对内在势作局部状态变分

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 上，取任意方差单位磁聚点 $P$ 及它的物理网。用[回路的径向项和非负核 (2)、(6)](potential.md#在回路中保留径向项)、[全部聚点的直臂逼近](uniform.md)和[横跨初盘的小盒](state.md)。本页把[不动场的单侧测试](../selection/turn.md)扩至全部磁聚点。分段回路的极限自身仍有一项径向导数，它在正的半径积分中相消，因而能对真实 $m(P)$ 保留上界的方向。

## 结论

对下文一套预先给定的物理试验，令 $\mathcal M$ 是其有限截断加固定余量后取下确界的读数。试验可以在不同物理网上用相同标签和位置。则对任意上述物理真空，以及[规定小盒](state.md#试验与上界)中的有界算子 $Y$，令 $\xi=Y\Omega$，要求 $Y$ 关于实时间平移的共轭范数光滑。有
$$
 \boxed{\quad
       \mathcal M(\Omega)=m(P),\qquad
       \mathcal M(\Omega+t\xi)\le m(P)+t\,\ell_P(\xi)
                            + C_Y t^2\log^2(e/|t|)
              \quad (0<|t|\ll1,\ t\in\mathbb R).
         \quad}                                                     \tag{1}
$$
$\ell_P$ 是实线性泛函，在 (7) 以绝对收敛的一阶项给出。选定的小盒可横跨初盘边界。在 (8) 的具体截断处还有两侧误差。对一般扰动态 $\mathcal M$ 只按本页试验定义，允许 $-\infty$。未把另一个物理网的真空实现为此扰动态，也未把 $\mathcal M$ 断言成所有这些局部方向上均可微。

## 具有临界指数一的非负核

取 $\kappa$ 的有界概率密度，紧支于 $(1,2)$ 内靠近一的一段，使
$$
     \mathbb E[\kappa\log\kappa+(\kappa+2)\log(\kappa+2)]
                                  <2d_0,\qquad d_0=\mathbb E(\kappa+1).
$$
可行，因为在一处有 $3\log3<4$。按各半概率令 $u=\log\kappa,\log(\kappa+2)$，记其分布为 $\nu$，$\widehat\nu(du)=e^u\nu(du)/d_0$。则 $\widehat\nu$ 是概率且 $\rho=\int u\,d\widehat\nu(u)<1$。用[延迟核 (5)](potential.md#正的延迟核)
$$
          k(0)=1/d_0,\qquad
         d_0 k'(s)=-\int k(s-u)\,d\nu(u)
$$
在 $s>0$ 定义，负轴取零。有
$$
         d_0^{-1} e^{-s}\le k(s)\le [d_0(1-\rho)]^{-1}e^{-s},
                    \qquad s\ge0 .                                 \tag{2}
$$
事实上 $a(s)=e^s k(s)$ 非负，由延迟式自零积分，
$$
        a(s)=d_0^{-1}+
          \int\!\int_{\max(0,s-u)}^s a(v)\,dv\,d\widehat\nu(u).
$$
取任一紧段上确界即得 (2)。下文的半径 $r=e^s$，因而对增长如 $r$ 的二次误差，在 $[0,T]$ 上只需付 $O(1+T)$。

## 实际试验

用[同一初盘的两次正离开口](state.md#试验与上界)，取 $\ell_0=\pi/8$，$h_0=\ell_0/n_0$，$n_0$ 为固定足够大的整数，$h_j=2^{-j}h_0$。在每对 $s,\kappa$ 上取[整数个弧长 (2)](../cofinal/loop.md#整数个弧长)在 $h_0$ 的右边作为 $F_0(s,\kappa)[\eta]$。只使用该处给定的普通信息及正离的条件信息表，每份取归一向量态后乘 $\|\eta\|^2$。再置
$$
     F_N(s,\kappa)[\eta]
            =F_0(s,\kappa)[\eta]-
                   \sum_{j<N}\frac{2\pi}{h_j}D_j(s)[\eta].
$$
这里 $D_j$ 使用初盘中心为原点、固定初切向的放置。$F_0$ 可独立放置。给 $T>0$，$N\ge0$ 为整数，$\eta\ne0$，定义
$$
 \begin{aligned}
    \mathcal M_{T,N}(\eta)
       &=C_*e^{-T}+
         \frac1{2\|\eta\|^2}
           \int_0^T k(s)\mathbb E_\kappa F_N(s,\kappa)[\eta]\,ds,\\
         \mathcal M(\eta)&=\inf_{T,N}\mathcal M_{T,N}(\eta).
 \end{aligned}                                                      \tag{3}
$$
$C_*>0$ 只需一个全体磁聚点共用的常数，见下文。$T$ 也可只取正整数。

说明一份对小盒可用的共同放置。在 $F_0$ 的单位图形上，选环中一点 $p$，不可在任何一份表的边界上，也避开每项所用的固定切口。这只需避开有限条弧和线段。先取容许的一个 $\kappa$，再缩小密度支撑至其邻域，便有一致正余量，仍保留 (2)。将整个表按 $r$ 放大，平移使 $p$ 对应到所选小盒中心 $x_0$。缩小小盒使其总在同一原子内，即对各开片，$O$ 要么包含在其内，要么与之相离。特别是 $O$ 在内盘与整外部之间的环内。所用的平移及旋转只需在读取真空时保持数值。$D_j$ 的放置仍保持不变，故小盒可以横跨那些盘边。

### 真空值

在真空上，
$$
        F_N(s,\kappa)[\Omega]
               =j(S_sP,\kappa)-B_{h_N}(S_sP,\kappa).
$$
起始等号由[整数弧长分割 (1)、(2)](../cofinal/loop.md#整数个弧长)的原格恒等式和[有隙物理等号 (2)](../cofinal/conditional.md#有隙条件信息)给出。这里仅使用该处分割，不用它在不动场上的缩角近似。各次差用[全部聚点上的曲臂差 (2)](readout.md#两只相切条件信息之差)。令 $F_\infty[\Omega]$ 为该不增极限。由[两翼积分 (1)](state.md#试验与上界)，在任意单位窗内
$$
   \int_n^{n+1}\mathbb E_\kappa
         (F_N[\Omega]-F_\infty[\Omega])\,ds\le C h_N^{1/40}.
$$
由[回路的径向项 (2)](potential.md#在回路中保留径向项)对各紧支光滑时间权的等式，几乎处处有
$$
       \tfrac12\mathbb E_\kappa F_\infty(s,\kappa)[\Omega]
                    =\int m(S_{s+u}P)\,d\nu(u)-d_0\partial_s m(S_sP).
$$
右边在任意单位窗的绝对值积分一致有界，因势有界且沿轨道不减、绝对连续。按 (2) 积分，$s>T$ 部分的绝对值积分至多 $C_* e^{-T}$，统一取此常数。再用[延迟核恒等式 (6)](potential.md#正的延迟核)，就有
$$
 \boxed{\quad
          0\le\mathcal M_{T,N}(\Omega)-m(P)
                         \le C(e^{-T}+h_N^{1/40}).
       \quad}                                                       \tag{4}
$$
这已证 (1) 的首式。未在单一半径上把 $F_\infty/2$ 直接换成 $m$。

## 起始表的一阶费用

对 $F_0$ 每份信息加入[有号相对熵 (3)](../selection/probe.md#从四个普通梯度到同一条件信息)，保留原有权重，所得二次型记 $L_{\rm start}$。普通信息加 $R_A+R_B-R_{AB}$，条件信息加 $R_{DA}+R_{DB}-R_D-R_{DAB}$。则
$$
   |L_{\rm start}[\xi]|\le C_Y e^s,\qquad
   |L_{\rm start}(\Omega,\xi)|\le C_Y e^{s/2}.                      \tag{5}
$$
以下在每个正项上分别证明。记该项为 $C(\eta)$，加入相对熵的形式为 $L$。每项真空值有共同常数上盖。普通信息由[曲边正离区域](../cofinal/arc.md#结论)，条件项用[有隙切口](../cofinal/cut.md#两处有限变化)。也可在 $S_sP$ 的单位几何上用[回路端点上盖](collar.md#同场端点)，这里全部角隙预先固定。

把 $Y$ 表为固定有限个同盒时间光滑酉 $U_i$ 的复线性组合，包含恒等。每个 $C(U_i\Omega)=C(\Omega)$，因为酉要么在其中一片内作自同构，要么与这些片都对易。对每个相对熵所用的有界区域 $W$，与 $O$ 同在半径 $Cr$ 的盘内。因而 $R_W(U_i\Omega)\le C_Y r$，用[盘到楔的模上界 (3)](state.md#两只端点盘和大半径)及内酉相对熵。对整外部及其与内盘的并，酉在补片内，故相对熵为零。对 $U_i\Omega$ 所张成的固定有限维空间的单位向量，取一组线性无关的生成元，其系数一致有界，态被有限混合态的固定倍数上盖。由[有限混合与标签熵](../selection/first.md#在一份正形式中扣去四个模对数)可知
$$
                        R_W(\eta)\le C_Y r\|\eta\|^2 .
$$
在这个空间上 $L$ 为二次型且 $L\ge-C_Y r$，右边表示相应倍数的范数平方。确实用[共同有限输出](../selection/first.md#在一份正形式中扣去四个模对数)作极化，正项非负和上述相对熵上盖先排除线性组合上的无穷值，再逐项取极限。也可按避开 $O$ 的切口取极限。把 $L+C_Yr$ 的正性用于有限张生成元，就有 $|L[\xi]|\le C'_Y r$。

为了得到第二个界，使用[二项混合估计 (10)](../selection/turn.md#有号试验在真空的一侧上盖)，令 $\eta_z=\Omega+z\xi$，$0<|z|\le1/2$，
$$
            R_W(\eta_z)\le C_Y |z|^2[r+\log(e/|z|)] .                \tag{6}
$$
于是 $L[\eta_z]\ge-C_Y |z|^2[r+\log(e/|z|)]$。取 $|z|=1/(2\sqrt r)$，选取相位使交叉项为 $-2|z|\,|L(\Omega,\xi)|$。代入 $L[\Omega]\le C$ 和已证的对角界，得所需 $C_Y\sqrt r$。这证明 (5)，不必估计移到远处的每只小盘上的模对数负部。

## 绝对收敛的线性项

取第二槽线性。置
$$
 \boxed{\begin{aligned}
      \ell_P(\xi)=\operatorname{Re}\int_0^\infty k(s)\,
       \mathbb E_\kappa\bigg[
             & L_{\rm start}(\Omega,\xi)
              -\sum_{j\ge0}\frac{2\pi}{h_j}L_j(s)(\Omega,\xi)\\
             &- F_\infty(s,\kappa)[\Omega]\langle\Omega,\xi\rangle
                               \bigg]\,ds .
 \end{aligned}}                                                     \tag{7}
$$
由 (2)、(5) 及[交叉项 (6)](state.md#横跨活动边)绝对收敛。$F_\infty[\Omega]$ 的绝对值积分也可先在每个 $\kappa$ 内取，因 $F_0[\Omega]$ 有界，且非负角档差在任意单位窗的积分可和。按 $s\le T,\ j<N$ 截断，并将末项换为 $F_N[\Omega]$，误差至多
$$
                 C_Y(e^{-T/2}+h_N^{1/80}\sqrt{1+N}) .
$$
每项中心化后的交叉形式就是实际普通互信息梯度或其缩缝的有号组合，见[允许横跨的小盒 (3)](../selection/probe.md#从四个普通梯度到同一条件信息)。这里只须对每个固定标签分别作缩缝，再积分及求和。未使用所有开角共同的缩缝速度。

对实 $t$，用 (6) 将起始项替换为 $L_{\rm start}$，并用[夹盘差 (2)](state.md#试验与上界)将每个 $D_j$ 替换为 $L_j$。后一步误差在 $\eta_t$ 上至多 $2t^2 P_{h_j}(s)[\xi]$，因为盘模对数消去真空。按[对角积分 (6)](state.md#横跨活动边)，各份二次型的对角贡献和上述误差，在乘权并积分后至多
$$
     C_Y t^2\left[\log(e/|t|)+1+T+
                                  \sum_{j<N}(1+T+j)\right].
$$
除以 $\|\eta_t\|^2$ 时使用真空读数和绝对收敛的一阶界，分母的一次项恰给 (7) 的末项。由 (4) 得
$$
 \begin{aligned}
  |\mathcal M_{T,N}(\eta_t)-m(P)-t\ell_P(\xi)|
   \le C_Y\big[&e^{-T}+h_N^{1/40}
           +|t|(e^{-T/2}+h_N^{1/80}\sqrt{1+N})\\
                &+t^2(\log(e/|t|)+(1+T+N)^2)\big].
 \end{aligned}                                                      \tag{8}
$$
取 $T=\lceil2\log(1/|t|)\rceil$，$h_N\asymp |t|^{80}$，右边至多 $C_Y t^2\log^2(e/|t|)$。对 (3) 取下确界得 (1)。向量方向及其支撑都不随这些截断移动。若要用 (8) 比较两份物理网，仍须在这一精度上将真实的有号读数差同一个具有受控费用的方向联系起来。
