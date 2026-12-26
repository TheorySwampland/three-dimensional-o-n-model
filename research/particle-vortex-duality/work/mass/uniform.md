# 同时弱电荷与去格距的经典斜率

**研究推导，待复核。** 保留[二维经典涡旋能量](classical.md#连续的变分数)及[点单极谱底的结论](vortex.md#结论)。以下补齐先前极限次序两端的量词。各格距仍然先作热力学极限，绝不在任一给定体积内令电荷和格距任意竞争。

## 固定配平点

设 $e\downarrow0$、$N\to\infty$，两速度任意。则
$$
    \boxed{\qquad
       \sup_{b\ge1}\frac{|e^2 m_{b,N}(0)-E_b|}{b}
                                 \longrightarrow0 .
      \qquad}                                                       \tag{1}
$$
$m_{b,N}$ 为物理单位的原格点源率。固定 $N$ 后体积门槛可以随 $N,e$ 改变。

下界已在[周期函数的估计 (6)](value.md#加在每个截面上的非线性函数)中取得。在该式先固定系数比例，$e$ 的门槛不依赖 $N$，[固定荷及单位荷下界](classical.md#有界截断与额外斜率)的格距门槛也不依赖 $e$。所以只要对每个固定 $b$ 给同样量词的上界，即可按[次可加的统一方法](vortex.md#统一所有整数荷)得到 (1)。

取[移动高度](alignment.md#结论) $h=h(e)$，满足 $a_h\asymp e^2(1+|\log e|)^6$。若 $N>h$，原[带权恢复](recovery.md#允许的背景和结论)的各界均在充分大环面上关于 $N>h$ 一致，行列式和完整回路的差在各固定层先送体积后为 $O(1+h)$。固定形状及 $T$ 后，$e^2$ 乘单点定标的有限部分误差一致趋零。短距离一处的[上界 (3)](trial.md#去掉距离无关的发散)所用正紧参考电荷在每个 $N$ 已可选定，因[有限层的校准增量 (5)](../diagonal/crossover.md#相邻的中心)给 $|\Delta_{N,K}|\le C e^2$，故对应参考质量增量确实小于零。参考层号 $N+K$ 一致趋于无穷。因此该段已得所需的固定荷上界。

## 格距尚未到达移动层

若 $N\le h$，令 $a=\epsilon=d5^{-N}$、$g=e\sqrt a$、$r=\sqrt a/e$，$\ell=-\log(e\sqrt d)$，则
$$
       r\ge c\ell^3,\qquad -\log g\asymp\ell,\qquad
       u=\ell^2+5^{-N/2}\ell^4,\qquad
           (u/r)^2(1+|\log a|)=o(1).                                \tag{2}
$$
最后一式用 $5^{-N/2}/r=e/\sqrt d$。$u$ 在这里是误差上限，不是另一个质量。对固定试探盒，用[按层的一致相位 (3)](alignment.md#对有符号历史的条件)直接做到 $k=N$，得到以概率 $1-o(1)$ 有共同规范使
$$
          |Z_N-r e^{i\theta}|\le C u,\qquad |B_N|\le C g u.
$$
其[反射估计](alignment.md#反射估计所需的概率)未使用 $h$ 以下另有细层，所需扩大允许包含 $C r_i$ 格的余地，$0\le i\le N$ 的颜色代价仍按 $O(\ell^3)$。任一固定盒可取任意固定的额外物理余量。最细实面等于主角由 Maxwell 直接控制。按[指定小规范](alignment.md#选键规范)把 $B_N$ 换成 $|B_N|\le Cg\ell^2$、在测试余量上 $\|(DK(0)[B_N])\mathbf1\|_\infty\le g^{15}$ 的代表。这里 $K$ 是最细磁 Laplace 加负质量，$L$ 即离散散度的相应符号，可直接用环面的 $d_{\rm lat}^*\Delta_+^{-1}F_N$。因最细 $L$ 为局部，外延不生误差。规范对整个盒的相位振幅至多 $Cgu/a=C u/r$，故标量估计保持。相位取间隔 $\ell^{-2}$ 的网，至少有一组固定 $\theta$ 的事件概率 $\ge c\ell^{-2}$。

在最细作用上直接使用[紧支确定场和平移恒等式](../convex/pole.md#紧支的确定场)，用相同的两符号 $\pm A_N$ 和[复形状 $\psi_\pm$](recovery.md#保留同一份噪声)，令
$$
         Z_N^\pm =Z_N+r e^{i\theta}(\psi_\pm-1).
$$
因原积分是复标量 Lebesgue 测度，固定全部键后，取同一规范中的这两份平移分别作保体积换元。规范只读原始键及必要的实面，标量移位物理支撑固定，变换也可在原键坐标中由相应相位读出。给定键和整数后的两标量平移无需依赖事件中其余的标量。实际的 Maxwell 交叉项在两符号下相消，无一步行列式及核常数。

此时[纯剩余值 (5)](recovery.md#纯剩余值的读数)可直接对每条最细键使用 $1-\cos(A_N(l))\le|\arg e^{i A_N(l)}|^2/2$。总代价乘 $e^2$ 后至多
$$
                      C(u/r)^2(1+|\log a|)=o(1)
$$
由该页 (3) 或直接沿直串分壳。含 $r\psi_\pm$ 的差只在离串正距离处使用确定势，可直接截成光滑势。[光滑形状的比较 (1)](connection.md#结论)在 $h=N$ 变成最细梯度与势能比较。为明确参数，在该证明中 $g=a/r$，$\|B_N\|_\infty/a\le C\ell^2/r=o(1)$，$K(0)$ 为最近邻 Laplace 加 $-4\kappa a^2$。作用于平滑表的 (2) 仍为 $O(a^2)$，噪声交叉项乘 $e^2$ 后只付 $Cu/r$。四次项亦只付 $Cu/r$，额外的原反项系数 $O(g^2)$ 由[原有界轨道](../diagonal/counterterm.md#由局部相互作用限制二次系数)给出，每站的改变量 $O(g^2 r^2)$ 只付总计 $C/r^2$。其余恰为最近邻能量的 Riemann 和。故[复标量恢复界](recovery.md#允许的背景和结论)的右端仍成立。

最后在 $N\le h$，逐荷的幂次定标对数乘 $e^2$ 为 $O_b(e^2\ell)=o(1)$，异号交叉项仍可舍去。参考距离一处的上界只用[完整 Coulomb 能上界](../lattice/maxwell.md#定理二分出-coulomb-自能)，即 $e^{\langle q,Gq\rangle/(2c_N)}z_{N}(q)\le1$。于是可在 $N\to\infty$、$e\downarrow0$ 的任意共同列上，照[固定荷试探](vortex.md#固定荷的两面界)先保持轴长和形状，再送轴长并取二维下确界，证得 (1)。

## 改变真空单位

给任意 $t_+<4\kappa$，在 $t\le t_+$ 置 $\lambda(t)=\sqrt{1-t/(4\kappa)}$。上述证明给
$$
 \begin{aligned}
      \sup_{b\ge1}
        \frac{|(e^2/\lambda^2)m_b(t)-E_b|}{b}&\longrightarrow0,\\
      \sup_{b\ge1}
        \frac{|(e^2/\lambda^2)m_{b,N}(t)-E_b|}{b}&\longrightarrow0
                         \quad\text{若另有 }\lambda\epsilon\to0,
 \end{aligned}                                                      \tag{3}
$$
第一式只要 $e/\sqrt\lambda\to0$，第二式也要此前提。两式使用原深窗内充分小的 $e$，可以固定 $e$ 送 $t\to-\infty$，也可令 $e\downarrow0$、$t$ 留在固定实紧段的深窗内。证明中[提前停止](../diagonal/segment.md#停在较细高度)后
$$
   d'=\lambda d5^{-i},\qquad e'=e/\sqrt\lambda,\qquad
        N'=N-i,\qquad \epsilon'=\lambda\epsilon ,
   \qquad i=\max(0,\lceil\log_5\lambda\rceil).
$$
$d'$ 在原允许的正紧段。新单位仍有共同的小场、几何、末层及原 $\mu_*$ 的有界轨道，[紧段的量词](../diagonal/uniform.md#要用的结论)可共用。上述气体、真空相位和试探只用这些前提。$N'\to\infty$ 等价于 $\lambda\epsilon\to0$。物理率乘回 $\lambda$，所以系数为 $e^2/\lambda^2$。

说明在这个换元下，短距离一处的上界仍可一致使用。对于 $N'>h(e')$ 不能直接估计 $e'^2\log(1/\epsilon')$。回原模型用[紧电荷的参考模型](trial.md#去掉距离无关的发散)中的**单极上界**，把原距离 $1/\lambda$ 改成参考距离 $\alpha/\lambda$。其中 $\alpha=5^{-K}$ 是[校准的离散步长](corridor.md#结论)。当 $e$ 固定但 $\lambda\to\infty$ 时也在同一紧盒，参考增量为负。若原 $e$ 处于参考电荷本身的正紧区间，可直接选 $K=0$。这给原格及新单位下同一 $R_{N,t}(q)\le C$，因格点 Coulomb 核及复行列式本来不变。因此新单位的距离一处由交叉项及行列式有限部仍有 $\limsup e'^2\log S_b(1)\le\pi b^2$。其它量词完全相同。

## 校准值以下

取[校准的参考电荷](corridor.md#定标点单极的高度变换)，记 $\alpha=5^{-K}$。在连续族上写
$$
       \lambda_*=\sqrt{(t_e^\diamond-t)/(4\kappa)} .
$$
当 $\lambda_*/e^2\to\infty$ 时，(3) 第一式可在此更宽范围成立，只须把 $\lambda$ 换成 $\lambda_*$。确实参考侧电荷 $e/\sqrt\alpha$ 在正紧段，质量平方增量 $u=4\kappa(1-\lambda_*^2/\alpha^2)$ 趋于负无穷，故可对参考侧的 $\lambda(u)=\lambda_*/\alpha$ 应用 (3)，再按[单位变换](corridor.md#定标点单极的高度变换)换回。此极限包含原 $t$ 可以逼近 $t_e^\diamond$。

对原格的任意共同列，宜直接用**有限层**值
$$
      \lambda_{*,N}=
             \sqrt{(4\kappa+\Delta_{N,K}-t)/(4\kappa)} .
$$
只要 $\lambda_{*,N}/e^2\to\infty$ 且 $\lambda_{*,N}\epsilon\to0$，(3) 第二式用 $\lambda_{*,N}$ 成立即由同一换元得到，因参考侧格距为 $\alpha\epsilon$。若想在此处直接换成 $\lambda_*$，需相对误差
$|\Delta_{N,K}-\Delta_K|=o(\lambda_*^2)$；每个固定 $e$ 先去格距时已有，未在任意移动的 $K$ 上假设这个速率。
