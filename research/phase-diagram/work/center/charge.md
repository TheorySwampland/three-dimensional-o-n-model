# 低频曲率与自由柱的固定中心

**研究推导，待复核。** 三维零场最近邻单位球面铁磁，整数 $N\ge8$，固定 $m_*(\beta)=0$ 的温度。沿用[低频曲率](../../../ising-to-o-n/work/continuity/smooth-charge.md)的记号，$g(t)$ 是一个内部平面的体化学势增压，
$$
             f(t)=2g(t)/t^2,\qquad
             F(k)=\widehat{\mathcal K}_{11}(0,k,k) .
$$
假设同温度齐次正场磁化 $M(h)\le C h^\alpha$，取 $0<\theta=\alpha/(1+\alpha)\le 1/5$。[稀疏揭示给出的新幂界](thinning.md)允许每个 $\theta<1/83$。也可用[旧单元的统一指数](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md) $\theta=1/126$。

## 结论

每个 $0<a<4\theta/9$ 都有某个 $\epsilon>0$ 使
$$
        f(t)\le F(t^a)+C t^\epsilon,\qquad 0<t\le1.                  \tag{1}
$$
于是令 $m=\lfloor N/2\rfloor$，取
$$
              0<\nu<\frac{\log m}{\log(9/(4\theta))},
$$
有
$$
  \boxed{\quad
       f(t)+F(t)\le C_\nu(\log(2/t))^{-\nu},\qquad
       q_L(B)\le C_\nu L(\log(2L))^{2-\nu}.
   \quad}                                                            \tag{2}
$$
$q_L(B)$ 是[两端自由柱的剩余对数配分](../../../ising-to-o-n/work/ising-ii/center.md)，横截面 $B$ 为两边与长度 $L$ 同阶的矩形。

特别地，**$N\ge374$ 的每个零磁化点上，普通自由立方盒在固定原点沿全部整数半边长局部收敛到唯一平移不变 Gibbs 态**。有界长宽比的居中长方体也成立。这里的范围由 $9\cdot83/4=186.75$ 与 $\lfloor374/2\rfloor=187$ 得到，取 $\theta$ 充分接近 $1/83$ 即可。若只用旧磁化指数，本单元的窗口比较也给出 $N\ge568$。只涉及这种边界，未证明所有 Gibbs 态相同。旧单元的[同一方法](../../../ising-to-o-n/work/uniform-phase-diagram/center/enlarge.md)给出 $N\ge852$。

## 由方向更新放大预测盒

取
$$
            3a/2<p<2\theta/3,\qquad l=\lceil t^{-p}\rceil .
$$
因此 $6p<1$。在[平面角积分](../../../ising-to-o-n/work/uniform-phase-diagram/center/angle.md)的普通或斜周期图上，记边数同体积 $V$ 同阶，环面尺度 $M$。对任意确定实边表 $|A|\le1$，取该文的分块 $D$、含一层外邻的 $D^+$、盒内角流条件方差 $V_D^+$，以及接触项之和减去各 $V_D^+$ 的 $H_l(A,s)$。条件方差只读 $D^+$ 内同一二维投影。该文 (2)、(3) 给出
$$
 \frac{2}{Vt^2}\log\frac{Z_M(tA)}{Z_M(0)}
   \le V^{-1}\lambda H_l+C t l^6,\qquad
           D(\lambda\Vert\mu_M)\le CVt^2 ,
$$
其中 $\lambda$ 是零场周期律 $\mu_M$ 按 $\exp(t^2 H_l/2)$ 的倾斜。展开余项只需 $t l^3$ 充分小。固定 $t$，$M$ 充分大时，$D^+$ 的大小至多 $C l^3$，重叠次数有界，块数与 $V/l^3$ 同阶。由[定长更新式 (1)](window.md)有
$$
     \limsup_{M\to\infty}\operatorname{av}_D
          \|\lambda_{x_{D^+}}-(\mu_M)_{x_{D^+}}\|_{\rm TV}
                 \le C l^{3/2}t^\theta\le C t^{\theta-3p/2}.
$$
分别对每块取最大耦合。$V_D^+\ge0$，而 $\mu_M[(V_D^+)^2]\le C l^6$ 由该文的无场角流四次矩。因此 Cauchy 给
$$
      \limsup_{M\to\infty} V^{-1}
                \sum_D(\mu_M V_D^+-\lambda V_D^+)
                \le C t^{(\theta-3p/2)/2}.
$$
接触项用[窗口耦合 (2)](window.md#较大投影)的欧氏部分即可，每点误差上极限至多 $C t^\theta$。故该角积分文的主不等式在这里的 $p$ 范围仍成立，余项随 $t$ 按正幂下降，一致于 $A$。

## 频率与两端

[有限频率证明](../../../ising-to-o-n/work/uniform-phase-diagram/center/frequency.md)中，随机反射和 Fejér 卷积只需 $2p>3a$，严格不等式留出的余量可容纳该文各项小正幂。具体地，取足够小的 $\eta>0$ 使 $2p>3a+70\eta,\ p>a+30\eta$。该文 (6) 中的预测误差至多 $C(t^{2p-3a-59\eta}+t^\eta)$，(7) 中的曲率项至多 $F(t^a)+C t^\eta$，块边界层误差为 $O(t^{\eta/2})$。以本页的角积分替换该文第三节的同一步即得 (1)。

取 $0<b<a<4\theta/9$ 使 $m b^\nu>1$，再取固定小 $\epsilon_1>0$ 使 $1+\epsilon_1<m b^\nu$。[正交平面比较 (1)](../../../ising-to-o-n/work/continuity/smooth-charge.md)给
$$
       f(t)\le\frac{1+\epsilon_1}{m} f(t^b)
                    +C t^{2(a-b)}+C t^\epsilon .
$$
与[原迭代及柱端积分](../../../ising-to-o-n/work/uniform-phase-diagram/center/decay.md)相同，将 $s^\nu f(e^{-s})$ 与 $bs$ 处的值比较并求几何和，得到 (2) 的第一式。分离 $L$ 的两端同轴实场的角曲率乘 $L/|B|$ 至多 $f(L^{-1/4})+O(L^{-1/2})$，在四图各自的端场积分上使用该上界，得到 (2) 的第二式。

可取 $\nu>1$ 时 $q_L=o(L\log L)$。由[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)向三轴逐个应用，任何聚点全平移不变，再用[零磁化点的平移不变态唯一性](../../../ising-to-o-n/work/continuity/face.md)即得所述全列结论。
