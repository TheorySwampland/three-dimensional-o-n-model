# 空间差集面积给低能投影和四分之一模范数

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任一磁聚点的[物理时空网](../armmotion/boost.md)，不假设伸缩不动。只需时间和空间平移的谱锥、[水平投影](../armmotion/boost.md#水平投影与物理网)、局域性及[零能真空唯一](../modular/reset.md#真空生成的部分)。第二节还使用 Tomita 式。以下内积在第二槽线性。

## 真空对易子在短时间的支撑

取非空有界零面开集 $A$，中心化的算子 $X\in\mathcal R(A)$，$\|X\|\le1,\ \omega(X)=0$。不要求 $X$ 自伴或按子片分解。记 $H$ 为物理时间能量，$P$ 为空间动量，$B_r$ 为零面上半径 $r>0$ 的开盘，取二维 Lebesgue 面积
$$
              V_r(A)=|(A-A)+B_r|,\qquad A-A=\{x-y:x,y\in A\}.
$$
对任意 $r,E,u>0$，
$$
   \boxed{\quad
     \|1_{H\le E}X\Omega\|^2\le C E\,\frac{V_r(A)}r,
         \qquad \|e^{-uH}X\Omega\|^2\le C\frac{V_r(A)}{r u}.
      \quad}                                                        \tag{1}
$$
也可对 $r$ 取下确界。对一只小盘给出的低能质量只付半径一次方，对多只小盘则随**不同位移**的占用面积而变。

令 $\psi=X\Omega,\ \varphi=X^*\Omega$，$U(t,x)=\exp(i tH+i x\cdot P)$，$\tau_{t,x}$ 为相应共轭。对 $0<t<r$，有
$$
    \omega([X^*,\tau_{t,x}X])
         =\langle\psi,U(t,x)\psi\rangle
                      -\langle\varphi,U(-t,-x)\varphi\rangle ,
$$
其模至多二，且 $x$ 在 $(A-A)+B_r$ 之外时为零。因为这时两份零面支撑经位移的每对点都相隔严格类空间距；对开片可先用紧内片再强星逼近。

用概率密度 $f_E(x)=E^2 e^{-E^2|x|^2/2}/(2\pi)$ 在空间积分，取虚部，再将时间从零积到 $r$。记 $\mu_\psi,\mu_\varphi$ 为两向量的联合平移谱测度，变量为 $(\lambda,p)$。得到
$$
       0\le
       \int e^{-|p|^2/(2E^2)}
               \frac{1-\cos(r\lambda)}{\lambda}
                       \,d(\mu_\psi+\mu_\varphi)(\lambda,p)
                   \le C r E^2 V_r(A).                              \tag{2}
$$
零能处取零。两项在同一边且非负，故不用估计高能尾对低能的抵消。若 $rE\le1$，在 $E/2<\lambda\le E$ 上，谱锥给 $|p|\le E$，整个权至少 $c r^2 E$。该带的谱质量至多 $C E V_r(A)/r$。向零按二幂求和，$\omega(X)=0$ 排除零能原子。若 $rE>1$，用 $V_r(A)\ge\pi r^2$ 即可。对第一项的分布函数用指数核分部积分得到热核版。

## 不要求模群具有几何作用

设 $N$ 为任一标准代数，$X_t=\tau_{t,0}X\in N$ 对 $|t|<d$ 成立。则
$$
        \boxed{\qquad
               j_N(X)=\|\Delta_N^{1/4}X\Omega\|
                                 \le C\sqrt{\frac{V_r(A)}{r d}} .
          \qquad}                                                  \tag{3}
$$
不论原来平面上该代数如何放置，只检查这段实时间包含即可。当 $A$ 有半径 $d$ 的开余量仍在 $N$ 内时，水平投影给出所需包含。

写 $\Delta=\Delta_N,\ J=J_N$，固定 $a=d/2$。在 $|z|<a$ 上取
$$
             L(z)=\frac14+\frac{i}{2\pi}
                          \log\frac{a+z}{a-z}.
$$
对数取右半平面的主支。$0<\Re L<1/2$，上半圆弧上实部为零，下半圆弧上为 $1/2$。在 $Q_n=1_{|\log\Delta|\le n}$ 上，按[两半圆的模带延拓](band.md#小时间内仍在同一侧)拼接
$$
         F_n(z)=
           \begin{cases}
             Q_n\Delta^{L(z)} e^{izH}\psi,&\Im z\ge0,\\
             Q_n\Delta^{L(z)-1/2}J e^{i\bar z H}\varphi,&\Im z\le0 .
           \end{cases}
$$
在实直径上，$\Delta^{1/2}X_t\Omega=J X_t^*\Omega$，两式相等。因此整盘全纯。对固定 $n$ 整盘范数有界，两端点以外可连续取到圆周。用圆周平均并在两弧上分别去掉纯虚模幂，有
$$
    \|Q_n\Delta^{1/4}X\Omega\|
           \le \frac1{2\pi}\int_0^\pi
               \big(\|e^{-a\sin\theta H}\psi\|
                        +\|e^{-a\sin\theta H}\varphi\|\big)\,d\theta.
                                                                    \tag{4}
$$
这是对任意满足时间包含的收缩都成立的不等式，自身不要求零面支撑或中心化。对本节的 $X$，两项均可用 (1)。$\int_0^\pi(\sin\theta)^{-1/2}\,d\theta<\infty$，送 $n\to\infty$ 即得 (3)。这里按圆盘边界改变模幂的实部，因而不必逐个模频带相加。

## 任意数目的小片

假设 $A$ 位于半径 $r$、中心 $x_1,\dots,x_k$ 的小盘之并。若全部 $x_i-x_j$ 可以被 $m$ 只半径 $r$ 的盘覆盖，则 $V_r(A)\le C m r^2$，在 (1)、(3) 中分别得到
$$
       \|1_{H\le E}X\Omega\|\le C\sqrt{mEr},
             \qquad j_N(X)\le C\sqrt{m r/d}.                       \tag{5}
$$
总能取 $m=k^2$，对等距直线阵列可取 $m\le2k$。**盘之间不要求分离**，中心也不必来自同一条直线。若 $\omega(X)$ 不为零，先减去均值，多付常数二。再有任意 $Z\in N$ 为收缩且同这批小盘的共同余量对易时，取共同余量的代数为中间代数，用[对易因子式 (1)](quarter.md#只向一侧留下小片)得到同阶的 $j_N((X-\omega(X))Z)$。特别可以将 (5) 应用于两份有界测量之间的真空协方差，另一端只用范数上盖。

(1) 与 (3) 是完整物理网上的真空向量估计，没有直接给任意参考系下的迹距，也没有把一般量子条件互信息按小盘拆成次可加的和。
