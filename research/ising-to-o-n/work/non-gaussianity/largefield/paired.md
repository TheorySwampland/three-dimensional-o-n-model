# 一组同号首穿和一根实探针的条件平方界

**研究推导，待复核。** 用[首穿前缀的粒子数](../schur/particle.md#记号)及[多条桥的共同极限](../schur/empirical.md#一个随机核)。三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 及宽二荷纪录。这里不需要可积二荷纪录。用全色高斯割，先热力学后格距。以下允许在同一侧保留任意一批首穿资料的经验分布，再看一根实色探针。三分量已经够用。

## 两个经验边缘

沿用非负窗 $f$ 和 $B(f,f)=1$，记 $E$ 为前缀报告的紧度量空间。保留每条 $f\to\theta f$ 桥两端的首穿，右侧资料按反射读。按[共同核的构造](../schur/empirical.md#构造)，可在同一子极限上得到随机概率 $\nu$ 于 $E\times E$。记
$$
                  \pi_L=\nu(\cdot,E),\qquad
                      \pi_R=\nu(E,\cdot).
$$
对任一非负窗 $g$，还可同时给出每条 $f\to\theta g$ 的两端前缀的随机测度 $\nu_g$，总质量 $B(f,g)$。不同的指定桥在**给定这批随机测度后**各取相应的测度作乘积。这里指对任何固定个数的指定配对，先把极限写成这些乘积的平均。理由是[撤去未读配对 (2)](../schur/particle.md#任意旧桥上的固定配对)允许每一条已读桥两端都筛选，加入可数个端窗标签后取可交换的极限即可。记 $\mu_g=\nu_g(\cdot,E)$，则 $\mu_f=\pi_L$，对有号窗按线性延拓。$\nu$ 的律在交换左右下不变。

对有界 Borel 函数 $F,G$，定义
$$
   [F,G]=\mathbb E\!\int F(\pi_L,\omega)
                 \overline{G(\pi_R,\omega')}\,d\nu(\omega,\omega').
$$
只写 $[\Phi,\Psi]_0$ 时，两者不再读额外的 $\omega,\omega'$。这两份型都半正定。对任意 $F,\Psi$ 还有
$$
     \boxed{\quad
       \left| \mathbb E\overline{\Psi(\pi_R)}
                           \int F(\pi_L,\omega)d\mu_g(\omega)\right|^2
               \le [F,F]\,[\Psi,\Psi]_0\,B(g,\overline g).
          \quad}                                                     \tag{1}
$$
颜色只用了一个复平面及一根垂直的实轴。这里 $g$ 可以在[磁场的一粒子空间](../schur/particle.md#记号)作完备化，先对指定的有限窗表及其复系数使用 (1)。

## 同时给出两侧筛选

取任一非负有界函数 $\Phi$，$Z_\Phi=[\Phi,\Phi]_0>0$，令
$$
      d\mathbb P_\Phi= Z_\Phi^{-1}\Phi(\pi_L)\Phi(\pi_R)d\mathbb P .
$$
对相应的条件平均，置
$$
       \overline\mu_{\Phi,g}
           =\mathbb E_\Phi[\mu_g\mid\pi_L],\qquad
          r_{\Phi,g}=\frac{d\overline\mu_{\Phi,g}}{d\pi_L}.
$$
则
$$
    \boxed{\qquad
            \mathbb E_\Phi\int |r_{\Phi,g}-B(f,g)|^2\,d\pi_L
                      \le B(g,\overline g)-|B(f,g)|^2 .
        \qquad}                                                      \tag{2}
$$
尤其可以取 $\Phi=\mathbf1_D$，只要 $\mathbb P(\pi_L\in D)>0$，因半正定性给 $Z_\Phi\ge(\mathbb E\Phi(\pi_L))^2$。还可令 $g$ 作用在任一固定有限维实子空间上，同时按二次型计算 (2)。

证明时在 (1) 取 $F(\pi,\omega)=\Phi(\pi)u(\pi,\omega)$、$\Psi=\Phi$。两侧的 Cauchy 给
$$
                 [F,F]\le Z_\Phi\,\mathbb E_\Phi
                                     \int|u(\pi_L,\omega)|^2d\pi_L.
$$
所以左侧向量在 $\mathbb P_\Phi$ 的 $\pi_L$ 边缘乘条件 $\pi_L$ 的二次空间上定义有界线性型，范数至多 $\sqrt{B(g,\overline g)}$。由 Riesz 表示得到所给密度和平方界。每一份总质量均为 $B(f,g)$，减去该常数即得 (2)。

(2) 对 $\Phi=1$ 仍然保留随机的 $\pi_L$，不同于只对一条桥取完全平均。它没有直接给出[四分量起的逐份收缩 (5)](../schur/empirical.md#从取等向量到面积权)，因为 $\mu_g$ 在 $\pi_L$ 给定后还可能有随机性，且平方界最后还对 $\pi_L$ 取均值。若额外已知 $\mu_g$ 由 $\pi_L$ 决定，则取遍 $D$ 可得逐份版。确实若某个有理线性组合在正概率集 $D$ 上违反平方界，取该 $D$ 同时筛选两侧，条件平均不再改变 $\mu_g$，便与 (2) 矛盾。

## 一根不能与辅助腿换色的实探针

在第一、二色平面放 $m$ 枚同号 $z_f$，在第三实色另放一枚 $Q_f^3$。全部向量都按[同号磁腿的首段构造](../schur/particle.md#同号磁腿)在同一套 Hermite 槽中同时抽取，乘
$$
         F\!\left(m^{-1}\sum_{i=1}^m\delta_{\omega_i},\omega\right),
$$
其中 $\omega$ 是第三色首穿，$\omega_i$ 为平面各条桥首穿。向量除以 $\sqrt{m!}$。左右两份相乘，平面标签不能同侧相接，第三色与平面正交，又在每侧各只有一个，因而第三色必定接到对侧的第三色。平面的 $m!$ 个识别给相同的积分。于是对任意连续 $F,G$，内积在先格距后 $m\to\infty$ 的次序下正趋于 $[F,G]$。确实给定共同核后辅助桥由 $\nu$ 独立抽取，两个经验测度分别趋于两边缘，最后一枚探针用同一份 $\nu$。这也证明两份型的正性。

右侧第三色改用 $Q_{\overline g}^3$，其乘子只取 $\Psi$ 作用在右侧的 $m$ 条辅助桥上，不读第三色前缀。交叉内积恰给 (1) 左侧模内的量。右侧自身平方里可先撤去第三色桥，因辅助报告不读它，得到 $B(g,\overline g)[\Psi,\Psi]_0$。应用 Cauchy 即得 (1)。推广到有界 Borel 时可按联合式中出现的有限个测度的边缘之和作有界连续逼近，再由 Cauchy 或支配收敛取限。
