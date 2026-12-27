# 强场下保留正角的整圈和余下的小角质量

**研究推导，待复核。** 在三维最近邻自由 XY，$\beta_\chi$，固定一份伸缩不动的磁聚点 $P$，用其完整物理网。设 $m=T^{1/(3-\Delta)}$，$\xi_T$ 是[三球面匀强正源](../hitting/hemisphere.md)的归一制备。用[大圆回路 (1)](../secant/equator.md#球面整圈)，$r$ 在
$$
             I\Subset\big(\arcsin(1/3),\arcsin(2/3)\big)
$$
的任一固定闭区间内，$h=\pi/(8n)$，$n$ 为正整数。条件信息始终以整份量子片为条件。

## 至三分之一次幂的开角

任给 $0<\sigma<1/3$ 和 $\epsilon>0$，有
$$
 \boxed{\qquad
     \int_I|\mathcal M_h^{\xi_T}(r)|\,dr
                      \le C_{I,\sigma,\epsilon} m^{-1+\epsilon} h^{-3},
              \qquad h\ge m^{-\sigma},\quad T\ge1 .
            \qquad}                                                \tag{1}
$$
[两份正离信息](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Loop/Info.lean)在原来有号表的上界中已经足够。这里给出其中每份负号项的上界，以便读取绝对误差。

取 $b=m^{-\tau}$，$2\sigma<\tau<1$，稍后把 $\tau$ 固定得充分接近一。两份普通互信息由[两片分离 (1)](../hitting/narrow.md#结论)至多 $C e^{-c m}$。对另外各项按[强源切口 (3)、(6)](../selection/opening.md#切口和两个预读块)处理。

* 两只缺口作测量时，给定的两根长管各在中间用一条经线截开。两端与被改动的缺口始终有固定余量。
* 底管 $T_h$ 的两端加长时，取正中经线。两端新增的 $E_h,F_{h,l}$ 各在对应的端点经线以外，到正中经线在环带中的距离至少 $c h$。沿经度的另一方向也有固定余量，因为 $l h\le3\pi/2$，每份端帽所占的额外经度至多 $r<\pi/4$，且 $r$ 留在紧区间内。切开后的两岸连同相应的新增片相隔至少 $c b$。

所有缝端所在圆弧皆是余纬 $\pi/2\pm r$ 的真圆，经线垂直于它。取宽 $c_0 b$ 的缝，$c_0$ 固定充分小，缝端及距端 $2b$ 的邻域均不碰新增片或原来的端帽。切口用球面经线及两侧小偏移，在固定立体图中保持统一的长度和角度余量。测量片可能有尖端，给定片以及单端、双端添满后的片仍是正则的管、环或截断管。按[切开后使用的形状](../cofinal/cut.md#一张固定的切口)可对同一处加厚使用精确对偶。所取格距先在每个 $T,h$ 下趋零，对 $h$ 无需一致的收敛起点。

在每个缝端取球面半径 $l_0=c_1 h$ 的小框，$c_1$ 固定充分小。把框外的给定并到远端后，框内仅以真圆的一侧作条件，近端距离该圆至多 $2b$，且在框中心 $l_0/100$ 内。因为 $b/h^2\to0$，按[真弧的半径平均 (1)](../selection/hinge.md#结论)，每个端点只付
$$
                  C_\tau (mb)^{C_1}
                           \frac b{h^2}\log(e h^2/b)
$$
的积分。这里用对称紧区间 $[a,\pi-a]$ 包住全部所需的真弧半径和补半径。每一份读数的真弧半径随 $r$ 变化的导数是 $+1$ 或 $-1$，共同转动不改源态。切口其余误差为 $O(m^{-\infty})$，由[变宽度下的原格预读 (2)](../hitting/narrow.md#结论)统一给出。全部条件项共 $O(h^{-1})$ 份，取 $(1-\tau)(C_1+1)<\epsilon/2$，对充分大的 $m$ 即得 (1)。有界 $m$ 时只有有限多个 $n$，用[固定正角表](../secant/branch.md#实际光滑逼近)即可。

## 剩下的确切极限

取非负光滑紧支 $\eta$ 于 $I$，积分为一。用 $h_j=\pi/(8\cdot2^j)$，以 $Q_{h_j,1},Q_{h_j,2}$ 记[两次有隙插入 (5)](../secant/equator.md#在实际条件信息中相消)，定义
$$
        L_j(T)=\frac{2\pi}{h_j}\int\eta(r)
                  \big(Q_{h_j,1}^{\xi_T}+Q_{h_j,2}^{\xi_T}\big)\,dr
                     \ge0 .
$$
取 $N=N(m)$ 使 $m^{-\sigma}\le h_N<2m^{-\sigma}$。有
$$
    \boxed{\begin{aligned}
        \sum_{j\ge N}L_j(T)
          &=-2\big[m(P)+\mathcal F(P)\big]+O_{\eta,\sigma}(m^{-\alpha}),\\
                  m(P)+\mathcal F(P)&\le 0 .
    \end{aligned}}                                                  \tag{2}
$$
其中 $\alpha>0$ 允许依赖 $P,\sigma$。确实[真源的二进差及极限 (2)](../secant/latitude.md#结论)和[赤道接触项 (10)](../secant/crease.md#回到球帽)给出精确望远镜及其末值。初值用 (1) 及 $\epsilon<1-3\sigma$，即得 (2)。若只要第二行，固定 $h$ 时丢掉全部条件项再用普通互信息衰减已足够。

所以 $\mathcal F(P)=-m(P)$ 等价于上式非负尾和在强度趋于无穷的某列上趋零。固定每项的衰减不能单独排除严格负的常数。这里已把可能的全部质量限制到小于 $2m^{-\sigma}$ 的开角。
