# 任意趋于无穷的次面积电荷选出同一个平面

取三维最近邻单位球面铁磁，固定有限整数 $N\ge2$ 和 $\beta>0$。用[定荷首态](../../continuity/charge-local.md)的零场圆柱。偶数边长 $L$ 的周期正方截面为 $\Lambda$，面积 $A=L^2$。时间先取无限长。记层内作用各半的转移为 $T$，给定第一平面总荷 $q$ 的首值、单位首向量和相对能量为
$$
             \lambda_q,\qquad \psi_q,\qquad E_q=\log(\lambda_0/\lambda_q).
$$
单层概率 $\mu_q$ 的密度是 $|\psi_q|^2$，参考为该层均匀球面概率的乘积。多层读数用该文 (1)，在有限 $L$ 容许为复测度。以下为研究证明，待复核。

## 结论

若 $q\to\infty,\ q=o(A)$，记最大磁化为 $m$，磁化 $mn$ 的齐次纯态为 $\nu_n$。在任意固定时空窗，首态读数趋于
$$
             \boxed{\qquad
              \int_0^{2\pi}\nu_{(\cos t,\sin t,0,\ldots,0)}
                                         \frac{dt}{2\pi}.
                    \qquad}                                            \tag{1}
$$
收敛按相对先验的密度一致成立。负荷先反射。$m=0$ 时与 $N=2$ 时已有[全列收敛](../../continuity/charge-local.md#结论)。新增的是 $N\ge3$ 有序时去掉[稀荷选态](../../continuity/charge-ordered.md)中 $q\gg L$ 或 $q\gg L\log L$ 的要求，包括 $q$ 任意慢地趋于无穷。这里不需先有首能量的等价式。

取 $N\ge3$，任一垂直于第一平面的单位方向 $U$ 也表示该自旋坐标。记 $U_r$ 为同层一个 $r\times r$ 正方形内此坐标的平均。实际有
$$
       \boxed{\qquad
        \mu_q U_r^2\le C_{\beta,N}
             \left(\frac1r+\sqrt{\frac qA}+\frac1q\right),
                     \qquad 1\le r\le L,\quad 1\le q\le A .
               \qquad}                                                \tag{2}
$$

## 一　余轴的时间差

写 $\mathcal V_q$ 为全层第 $q$ 荷的整个空间，$d=E_{q+1}-E_q$，$P_q=T|_{\mathcal V_q}/\lambda_q$。对任意实列 $f$ 置 $B(s)=\sum_x f_x U_x$。则
$$
   \|e^{tB}P_q e^{-tB}\|
                  \le e^{t^2\|f\|_2^2/(2\beta)} .                    \tag{3}
$$
确实，令 $a_x=t f_x U/(2\beta)$。在竖键上写出
$$
 e^{-\beta |s_x-s'_x|^2/2+t f_x U\cdot(s_x-s'_x)}
  = e^{t^2 f_x^2/(2\beta)}
              e^{-\beta|(s_x-a_x)-(s'_x+a_x)|^2/2}.
$$
右侧高斯核可按[切面分解](../../phase-diagram/normal.md#二反射损失是一个平方)写成两个向量的内积。张量积后连同原常数和横层半权，把这两个端映射分别限制到 $\mathcal V_q$。各自与自身配对时位移相消，所得算子都是 $T|_{\mathcal V_q}$，故 (3) 由 Cauchy 得到。使用 $P_q$ 的共轭时需要 $B$ 保持荷，此处由 $U$ 的选择保证。

以 $\psi_q$ 测 (3)，在零点取实部的二阶项。$B\psi_q$ 关于 $U$ 反射为奇，按[奇扇区首值](../../continuity/charge-face.md#奇扇区的首值)有
$$
  2(1-e^{-d})\mu_q B^2
       \le 2\langle B\psi_q,(1-P_q)B\psi_q\rangle
       \le \|f\|_2^2/\beta .
$$
由[整层荷能量界](../../phase-diagram/flux.md)与[荷凸性](../../continuity/charge-face.md)，
$$
              c q^2/A\le E_q\le Cq,\qquad
                          d\ge E_q/q\ge c q/A .
$$
从而对任意 $R\le L$，
$$
                  \mu_q U_R^2\le C q/(E_q R^2).                      \tag{4}
$$

## 二　横向的两种平均

对 $1\le r\le R\le L$，
$$
                  \mu_q (U_r-U_R)^2
                  \le C\left(\frac1r+\frac{R^2 E_q}A\right).         \tag{5}
$$
两窗取同一角点。在每层用 $D$ 表示这两种平均算子的差，取遍全部平移，$Y(s)=\|D U\|_2^2$。对全层转移和 $b=c_\beta/R^2$ 有
$$
                \log\|e^{b Y/2}T e^{b Y/2}\|
                      \le \log\lambda_0+C b A/r .                    \tag{6}
$$
这是[两个平均的指数估计](../../periodic-threshold/selection.md#一熵与两个不同窗口的自旋平均)的单层版。取偶数时间周期 $a$，原零场周期律下所有层的 $D U$ 组成的向量，其线性指数矩由协方差 $\mathcal C=\beta^{-1}D\mathcal L^{-1}D^*$ 的高斯控制，$\mathcal L$ 为三维正格点 Laplace，常数模去掉。见[周期高斯支配](../../periodic-threshold/weak.md#二含均匀场的周期高斯支配)。横向频率为 $p$ 时，$|\widehat D(p)|\le C R|p|$，故 $\|\mathcal C\|\le C_\beta R^2$。固定 $L$ 送 $a\to\infty$ 后，时间频率积分在 $p\ne0$ 时至多给 $C_\beta/|p|$，在 $p=0$ 时 $D$ 为零。因此
$$
 \lim_{a\to\infty}\frac{\operatorname{Tr}\mathcal C}{a A}
       \le \frac{C_\beta}A\sum_{p\ne0}\frac{|\widehat D(p)|^2}{|p|}
       \le C'_\beta/r .
$$
最后一步在 $|p|\le1/r$ 直接求和，在其余部分用 Parseval 和 $1/|p|\le r$。取 $2b\|\mathcal C\|\le1/2$，用独立标准高斯把 $e^{b\sum_t Y(s_t)}$ 写成线性指数的平均，上界的对数至多为 $2b\operatorname{Tr}\mathcal C$。这给出 (6)。

另一方面，$\log\|e^{tY/2}T e^{tY/2}|_{\mathcal V_q}\|$ 是凸函数。可将范数改写为 $T^{1/2}e^{tY}T^{1/2}$ 的限制范数，对每个向量用 Hölder，再取上确界。用 $\psi_q$ 即得它在 $b$ 处至少为 $\log\lambda_q+b\mu_q Y$。与 (6) 合并，利用横向平移不变性即证 (5)。

## 三　取尺度及推论

在 (4)、(5) 取
$$
           R=\min\left(L,\left\lceil
                         (q A/E_q^2)^{1/4}\right\rceil\right).
$$
未碰上限时两项至多 $C\sqrt{q/A}$，取整增加的 $E_q/A$ 也受此控制。碰上限时 (4) 至多 $C/q$。若 $r>R$ 则直接在 (4) 用 $r$。这给 (2)。

取任一局部聚点。由[定荷局部分类](../../continuity/charge-local.md#结论)，它是 $\nu_n$ 的混合且在第一平面内转动不变。在每个纯态内，同层正方形平均均方趋于相应的磁化分量，由[空间混合](../../continuity/ergodic.md)即可。先送 $L\to\infty$ 再送 $r\to\infty$，(2) 使每条余轴的磁化平方均值为零。$m>0$ 时这确定了混合。密度一致性沿用同一局部分类，证明 (1)。

若分别指定几个正交平面的非负荷 $q_b$，总数 $q\to\infty,\ q=o(A)$，$q_b/q\to p_b$，则[分别定荷的公式 (1)](../../continuity/charge-plane.md)在这一整段范围成立。各平面内的磁化模平方几乎必然是 $m^2 p_b$，角度独立均匀，余轴磁化为零。只指定总荷并在首空间平均时，方向在这些平面的直和内均匀。这是因为该文的相干张量反演只需单平面 (1) 和固定窗一致界，均已具备。本文始终使用无限时间首态，尚未把 (2) 中的奇扇区间隙直接用于有限时间热迹。
