# 同场镜像重叠的任意正剂量

**研究推导，待复核。** 取三维 $\beta_\chi$ 自由 XY，假设[非零全格距极限](../normalization.md)。由[严格端点](../endpoint/strict.md)有 $1/2<\Delta<3/4$。令 $G(x,y)=\langle s_x^1s_y^1\rangle$，$a_R^2=G(0,Re_1)$，$B_R=R^3a_R^2$。镜像重叠使用**同一张原格点图**。下面直接给出[共享报告](../entropy/shared.md#格点尾本身给出对角积分上界)所用的指数矩，不要求真实对角积分、柱曲率或报告精度尾已有上界。

## 一般非负权

取固定倍数的立方体 $D_R$，点数 $N\asymp R^3$。令 $J$ 为其上的实对称矩阵，逐项非负，$\|J\|_{\rm op}\le1$。置
$$
     O_J=\frac1{2B_R}\sum_{x,y\in D_R}J_{xy}\,s_x\cdot s_y,
      \qquad P(t)=\log\mathbb E\exp\big(t(O_J-\mathbb E O_J)\big).
$$
则存在有限的常数 $A,C$，对一切 $R,J,t\ge0$ 有
$$
        \boxed{\qquad
           0\le P(t)\le C t^2(1+t)^A .
        \qquad}                                                      \tag{1}
$$
这里 $J$ 逐项非负即可，无需半正定。对角元只产生确定数，可直接删去。对非负矩阵这不增大算子范数。更一般地，$D_R$ 内可只取任意子集上的 $J$，其余行列补零。

## 第一次用新增边

以 $\mathbb E_t$ 表按 $e^{tO_J}$ 增权后的期望，定义矩阵
$$
         C_t(x,y)=B_R^{-1}\mathbb E_t[s_x^1s_y^1],\qquad C_0=C .
$$
以下 $C$ 作矩阵时写作 $C_0$，数值常数仍用 $C$。逐项有
$$
                 0\le C_t-C_0\le t C_0 J C_t .                      \tag{2}
$$
下界为 Ginibre。先在有限自由耗尽图证明上界。把强度 $tJ_{xy}/B_R$ 当作单独的新增边，即使原来两点相邻也保留两类边标号。对从 $a$ 到 $b$ 的[实色路径](../arm/vacuum.md#记号与抽路)，完全不经过新增边的部分至多为原二点。确实，给一条只走原边的路并固定它留下的振幅 $p$，多出的配分比为
$$
              \frac{Z_{p,t}/Z_t}{Z_{p,0}/Z_0}\le1 ,
$$
因为 $\partial_t\log Z_{p,t}$ 是带振幅的非负点积和，增边并恢复显式振幅只使期望上升。这里 $Z$ 为全图配分，$t$ 加在所有新增边。

对其余路径，切开首次经过的新增边 $x\to y$，把两半边改成两枚同色标签，付 $tJ_{xy}/B_R$。第一段从 $a$ 到 $x$ 只走原边，保留路径和标记后所付额外比值仍为上式。第二段在振幅为 $p$ 的增强图中从 $y$ 到 $b$，总权至多 $B_R C_t(y,b)$。这里按顺序先抽第一段，第二段及所有真空圈仍可任意经过新增边；标出边副本时其重数消去指数展开的阶乘。具体的两段抽取亦见[首次进入](../amplitude/entrance.md#首次进入的核)。对第一段积分并按有向 $x,y$ 求和得 (2)。固定 $R,t$ 时增权只涉及有限多个有界变量，可取全格极限。

## 控制增强图的大特征值

取 $2\Delta<b<3/2$。由[格点二点幂界](../normalization.md#由格点直接取低维磁迹)，有
$$
        C_0(x,y)\le \frac{C}{N}
                      \left(\frac{R}{1+|x-y|_\infty}\right)^b,
                         \qquad \|C_0\|_{\rm HS}\le C .              \tag{3}
$$
记 $\lambda=\|C_t\|_{\rm op}$。$C_t$ 为半正定矩阵，逐项非负，可取非负单位顶特征向量 $v$。由 (2) 和 (3)，
$$
   \|C_t\|_{\rm HS}\le C(1+t\lambda),\qquad
                     \lambda\le C+t\lambda v^\top C_0 Jv .          \tag{4}
$$
第一式只需对逐项上界取平方和，再用 $\|C_0JC_t\|_{\rm HS}\le\|C_0\|_{\rm HS}\lambda$。

若 $\lambda$ 比 (4) 第二式的常数大两倍，则 $v^\top C_0Jv\ge1/(2t)$。取
$$
                \rho=c(1+t)^{-1/(3-b)} .
$$
将 $C_0$ 分成 $1+|x-y|_\infty\le\rho R$ 以及其余两部分。近部分的算子范数由行和至多为 $C\rho^{3-b}$，当 $\rho R<1$ 时取空。远部分逐项至多为 $C\rho^{-b}/N$。取 $c$ 充分小，则
$$
      \frac1{4t}\le C\rho^{-b}
                      \frac{\|v\|_1\|Jv\|_1}N
                     \le C\rho^{-b}\frac{\|v\|_1}{\sqrt N}.
$$
故大特征值的非负方向与常向量有定量重叠。用半正定性投影到该方向，再包括有界 $\lambda$ 的情形，得到
$$
   \lambda\le C\left[1+(1+t)^{6/(3-b)}
                       \frac{\mathbf1^\top C_t\mathbf1}{N}\right].
                                                                    \tag{5}
$$
此外，若每列和至多为一，则 $\|Jv\|_1\le\|v\|_1$，指数可取 $3/(3-b)$。

## 磁窗矩与熵

令 $F=(N a_R)^{-1}\sum_{x\in D_R}s_x^1$。则 $\mathbf1^\top C_t\mathbf1/N=(N/R^3)\mathbb E_t F^2$。原图的[严格次二次增压 (2)、(3)](../arm/power.md#结果)给某个 $p>2$ 和 $c>0$ 使
$$
                              \mathbb E e^{c|F|^p}\le C .
$$
实际上该文的第 $k$ 阶范数至多 $C k^{(1-\omega)/(2-\omega)}$，可取 $p=(2-\omega)/(1-\omega)$。记 $H_t=tP'(t)-P(t)$，即增强图相对原图的熵。对增权密度用 Jensen，
$$
   c\mathbb E_t |F|^p\le H_t+\log\mathbb E e^{c|F|^p},\quad
           \mathbb E_t F^2\le C(1+H_t)^\alpha,\qquad \alpha=2/p<1 .
                                                                    \tag{6}
$$
由旋转对称，$P'(t)=\operatorname{Tr}(J(C_t-C_0))$。这里两色恰消去 $O_J$ 中的 $1/2$。故由 (2)、(4)，
$$
   0\le P'(t)\le t\operatorname{Tr}(JC_0JC_t)
          \le C t\|C_t\|_{\rm HS}\le C t(1+t\lambda).
$$
$P(t)\ge0$，从而 $H_t\le tP'(t)$。代入 (5)、(6)，
$$
          P'(t)\le C t(1+t)^{1+6/(3-b)}(1+tP'(t))^\alpha .
$$
因 $\alpha<1$，分 $tP'(t)\le1$ 和 $>1$ 两类，立即有 $P'(t)\le C t(1+t)^A$，$A$ 为有限常数。积分得 (1)。此处没有用热图的二点幂界，只有未增边的图须满足 (3) 和磁窗矩输入。

## 同场镜像

令 $D$ 和镜像 $\vartheta D$ 都在 $D_R$ 内，间隔至少 $uR$，$0<u\le1$。取 $J$ 使两集合中对应位置互换，其他行为零。则
$$
               O_J=B_R^{-1}\sum_{i\in D}s_i\cdot s_{\vartheta i}.
$$
其均值至多 $C u^{1-b}$，因为距镜面 $l$ 的一层至多有 $CR^2$ 点，按 (3) 沿法向求和。由非负复荷展开，所有阶 $\mathbb E O_J^k\ge0$，故 $\mathbb E e^{-t O_J}\le\mathbb E e^{t O_J}$。于是
$$
   \boxed{\quad
     \log\mathbb E e^{t|O_J|}\le\log 2 + Ct u^{1-b}
                                      + C t^2(1+t)^A,\qquad t\ge0 .
   \quad}                                                          \tag{7}
$$
特别在正的固定间隔下，$O_J$ 有一致的 $\mathbb E e^{c|O_J|^{1+\epsilon}}$ 界，某个 $\epsilon>0$，由优化指数 Markov 即得。[共享报告的固定精度极限 (3)](../entropy/shared.md#固定精度的反射极限)中，用 $2t$ 处的 (7) 直接截掉 Hermite 高阶尾，其余分离核论证照用。这里消去的是**固定**精度处的可积性前提，仍须处理该文的高精度尾 (L)。

对紧贴镜面的 $D$，即使 $\mathbb E O_J$ 发散，式 (1) 仍在扣去精确均值后给正剂量上界。与[近面薄带](../pressure/mirror.md)相比，本推导需要严格 $\Delta<3/4$ 及原图上的磁窗矩增益，但不需要把整盒先切成若干小剂量带。
