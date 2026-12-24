# 磁旋转给出连续单调的振幅路径

**研究推导，待复核。** 沿[按条件磁响应取点](../thickness/shift.md)的 W、可积纪录和牛顿极限，三维最近邻 $N=3,4$，在[偶周期端点](../../continuity/endpoint.md)先送热力学极限。记 $G(x)=1/|x|$，沿[零场路径平移](../thickness/square.md)的纯张量情形 $K_0=0$，分块维数 $d,e\le2$，$\lambda=d/N,\ c=1-\lambda$。正数 $\alpha$ 和磁窗归一与原页相同。取一份固定非零非负光滑紧支磁窗 $f$，记 $p_f=G*f$。

## 极限路径

存在 $T>0$ 及随机分布的连续路径 $D_t$，$-T\le t\le T$，每个边缘相对
$$
         D=\alpha(cP_A-\lambda P_B),\qquad
            P_E=\tfrac12\sum_{j\in E}{:X_j^2:}
$$
的零场律有一致二阶密度界。这里 $X_j$ 是独立的牛顿磁高斯。$D_0$ 恰服从该零场律。对每个固定 $t$，用[振幅的局部恢复](../thickness/recovery.md#结论)从 $D_t$ 恢复 $P_A(t),P_B(t)$，它们有连续路径版本。存在随时间可测的非负局部有限测度 $\Gamma_t$，使几乎处处对全部 $s<t$，
$$
   \boxed{\qquad
      P_A(t)-P_A(s)=P_B(s)-P_B(t)
       =\frac{D_t-D_s}{\alpha}
       =\frac1\alpha\int_s^t\Gamma_u\,du .
                 \qquad}                                             \tag{1}
$$
因此两块平方之和全程不变。任一非零非负光滑紧支 $v$ 有
$$
        c_{v,f}(t-s)\le \mathbb E[(D_t-D_s)(v)]
                                      \le C_{v,f}(t-s).
$$
取非负光滑紧支的近似单位 $\eta_r$，固定紧盒 $K$，则有
$$
         \mathbb E\int_{-T}^T\int_K
                  (\eta_r*\Gamma_t)^2\,dx\,dt
                     \lesssim_{K} r^{-1},
                                  \qquad 0<r\le1.                  \tag{2}
$$
由时间 Cauchy，$D_t-D_s$ 的相同空间积分期望至多为 $C_{K}(t-s)^2 r^{-1}$，见下文随时间的局部估计。仍未从 (1)–(2) 推出矛盾。

## 有限图的常微分方程

在有限偶周期图上取 $a_i=|P_A s_i|^2$，$X_i=\sqrt2\,s_i^X,\ Y_i=\sqrt2\,s_i^Y$，两轴各在一块。磁窗 $X(f)$ 取 $X_i$ 在 $f(i/R)$ 下的和除以 $R^3\sqrt{g_R}$，另一轴相同。帽表示给定全部 $a$。定义
$$
 \begin{aligned}
       B_i(a)&=\widehat{X_iY_i X(f)Y(f)}
                    =\widehat{X_i X(f)}\,\widehat{Y_i Y(f)},\\
       J(a)&=\widehat{X(f)^2-Y(f)^2}.
 \end{aligned}
$$
$B_i\ge0$，$J$ 逐坐标不减，来自两个条件角图的独立及 Griffiths 或圆周 Ginibre。有限图上这些量在闭立方体上光滑，且 $B_i$ 含因子 $a_i(1-a_i)$。确实将角配分及分子按耦合展开，逐点角积分迫使每种半径的幂为偶数，带一根本点磁腿的非零项在本点的总次数至少二。展开在有界半径上有绝对收敛的指数上界，分母在闭立方体严格正。

按全部格点上的共同旋转 $\mathcal R X_i=Y_i,\ \mathcal R Y_i=-X_i$，有 $\mathcal R a_i=X_iY_i$。将 $X(f)Y(f) F(a)$ 作旋转分部积分，得
$$
                      \mathbb E B\cdot\nabla F=\mathbb E J F .        \tag{3}
$$
取流 $\Phi_t$ 为 $\dot a=B(a)$ 的解。有限图上可正反运行任意有限时间，不离开原立方体。由 (3)，振幅原律 $\mu$ 在该流下的像有密度
$$
       L_t(a)=\frac{d(\Phi_t)_*\mu}{d\mu}(a)
              =\exp\left(\int_0^t J(\Phi_{-s} a)\,ds\right).
$$
可在开立方体用 (3) 得到加权散度再作通常换元，边界零测。$J(\Phi_s a)$ 随 $s$ 不减，包括 $t<0$ 在内都有
$$
                    L_t(a)\le \exp(t J(a)).
$$
由[磁窗矩及变测度](../cascade/switch.md#两个相反方向的开关)所用的普通磁窗次高斯矩及条件 Jensen，取 $T>0$ 足够小，得到
$$
              \sup_{|t|\le T}\mathbb E L_t^4\lesssim_f1,\qquad
                \sup_{|t|\le T}\mathbb E L_t^{-1}\lesssim_f1 .       \tag{4}
$$
第二式因 $\int L_t^{-1}d\mu=\int L_{-t}^2 d\mu$，可将 $a=\Phi_t b$ 代入验证。若先从次高斯矩的极限上界出发，对每个 $R$ 将周期取得足够大，使零场磁窗方差有统一上界即可。

## 测度取极限

写 $m_R=R^3 b_R$。沿流置
$$
     D_{R,t}=\frac1{m_R}\sum_i(a_i(t)-\lambda)\delta_{i/R},
          \qquad
     \Gamma_{R,t}=\frac1{m_R}\sum_i B_i(a(t))\delta_{i/R}.
$$
在周期盒的中心使用格点代表，取盒边与 $R$ 的比趋于无穷。则 $D_{R,t}-D_{R,s}=\int_s^t\Gamma_{R,h}\,dh$。对任一固定紧集 $K$，$\Gamma_{R,t}(K)$ 在一切固定阶上有统一矩。实际上先在零时刻用稍大的非负光滑窗，取帽以前是一枚无迹张量窗乘两个磁窗，按[任意权张量矩](../../large-charge/tensorhardy.md#结论)及 Hölder 即可。再用 (4) 换律。相同论证控制 $D_{R,0}$ 的任一固定测试。全部有限窗口的静态估计先在热力学极限使用，再将有限周期沿可数测试及固定阶矩取足够大的对角列。这里的帽虽然读全图，但只用 Jensen 上界，或将只读振幅的因子送入帽内取消条件期望。

取 $D_{R,0}$ 的分布极限及正测度 $dt\,\Gamma_{R,t}$ 的联合局部弱极限。对后者任一非负空间测试 $v$，各个 $p>1$ 固定时，时间密度在 $L^p([-T,T])$ 的范数有一致的 $p$ 次矩，故极限仍有该性质。这可用对偶可数测试写出范数再用下半连续性。用控制各紧盒的可数个测试，得到极限的时间分解 $dt\,\Gamma_t$。按每个光滑空间测试，累积过程沿此联合极限在连续路径中收敛，因为极限在时间上无原子，正测度的分布函数因此一致收敛。带号测试先拆开。于是得到 $D_t$，其固定时刻的密度界从 (4) 的线性测试不等式传到极限。也可先只取可数稠密测试和时间，利用正增量在每个紧盒的总质量控制延拓到任意时间。

$\mathbb E\Gamma_{R,0}(v)\to\alpha\int v p_f^2>0$，这是[跨块两臂取点 (1)](../thickness/shift.md#两种正测度)取常数测试。因二阶矩有界，$\Gamma_{R,0}(v)$ 有固定正概率超过固定正数。由 (4) 第二式和 Cauchy，同一事件在任一 $|t|\le T$ 的像律下仍有固定正概率。取时间积分并用上述矩界给期望收敛，得到 (1) 后的上下界。

## 沿流的取点律

记 $M^{XY}$ 为[零时刻的两臂正测度](../thickness/shift.md#两种正测度)，可与 $D$ 沿同一列再取联合极限。若 $F$ 是有界可测函数，在 $x$ 上支于紧集 $K$，则
$$
 \begin{split}
    &\left|\mathbb E\int dt\int F(t,x,D_t)\,\Gamma_t(dx)\right|\\
    &\qquad\le C_{K,f}
      \left(\int dt\,\mathbb E\int |F(t,x,D)|^2\, M^{XY}(dx)
                                                       \right)^{1/2}.
 \end{split}                                                        \tag{5}
$$
确实有限图上先按 (4) 换回原律，在 $dt\,d\mu\,\Gamma_{R,0}(dx)$ 上作 Cauchy，使用 $\mathbb E[L_t^2\Gamma_{R,0}(K)]\lesssim1$。先对连续有界柱测试用联合收敛，再对有限测度作稠密延拓。时空中带号测试的收敛只需 $D_{R,t}$ 在所用的固定有限套测试上的一致收敛，以及固定紧集上总质量的一致可积性。可把 $K$ 放入略大的紧盒做截断。

用[局部平方](../thickness/recovery.md#局部平方)的非负对称 $\eta$、$C_\eta$ 及
$$
     A_n(U;y)=\frac1{2 C_\eta n}\sum_{j=1}^n r_j
                  (\eta_{r_j}*\eta_{r_j}* U)(y),
                         \qquad r_j=2^{-j} .
$$
则按 (5) 左边的取点律，在每个紧盒有
$$
              A_n(D_t;y)\longrightarrow
                      \alpha(c-\lambda)/2
                                   \quad\text{于一次平均}.          \tag{6}
$$
为证此式，只须在 (5) 右边证二次平均收敛。在静态取点公式中，$D$ 换成 $D_0+c L_{yf}-\lambda L'_{yf}$，两份归一参考桥独立，且独立于零场 $D_0$。零场项的二次矩为 $O(1/n)$，用协方差 $C G^2$ 对两尺度卷积，比例为 $r/s\le1$ 时按 $C r/s$ 估计。

一条桥上令 $k_r=\eta_r*\eta_r$。$r(k_r*L_{yf})(y)$ 的期望是 $\alpha C_\eta+O(r)$。在 $r\le s$ 时二访按次序展开，与[环窗计算](../thickness/point.md#各个尺度的一访和二访)相同，协方差为 $O(r/s+s)$。这里光滑窗允许穿过中心，细节是
$$
    \int k_s(y-z)G(z-w)\,dz\lesssim s^{-1},\qquad
    \int k_s(y-z)|G(z-w)-G(z-y)|\,dz\lesssim r/s^2
$$
在 $|w-y|\le C r$ 时成立，后式用梯度模 $|x|^{-2}$ 局部可积。因此先小后大时可把第二根核的起点移到 $y$，反序按上述首式及
$\int k_s(y-z) G(z-y)G(z-w)\,dz\lesssim s^{-2}$
多付 $O(r/s)$ 即够。$p_f$ 在固定紧盒光滑且有正下界。按 $j$ 求平均，所列的 $O(r/s+s)$ 在双和后除以 $n^2$ 趋零。这就证明 (6)。也得到逐个尺度的 $r_j(\eta_{r_j}*D_t)$ 在取点律下的局部一次绝对矩有统一上界，允许中心再偏移 $O(r_j)$，只须对光滑核作同样的二次矩估计。

## 两块以同一速率交换

对光滑紧支 $v$，记
$$
      S_n(U;v)=\frac1{2 C_\eta n}\sum_{j=1}^n r_j
        \int v(x)\left[(\eta_{r_j}*U)(x)^2
                 -\mathbb E (\eta_{r_j}*D)(x)^2\right]dx .
$$
用[零场二次提取](../thickness/recovery.md#局部平方)与固定时间的二阶密度上界，
$$
           S_n(D_t;v)\to
      \alpha^2(c^2 P_A(t)+\lambda^2 P_B(t))(v)
                                          \quad\text{于一次平均}.
$$
另一方面在每个固定尺度，$D_t$ 平滑后在时间上绝对连续，故
$$
   S_n(D_t;v)-S_n(D_s;v)
       =2\int_s^t\int v(y)A_n(D_h;y)\Gamma_h(dy)\,dh+o_{L^1}(1).
$$
误差来自把 $v(x)$ 改成 $v(y)$，用 $O(r_j)$ 的模以及上一节末尾的一致界求和。由 (6)，右边趋于 $\alpha(c-\lambda)(D_t-D_s)(v)$。与 $D=\alpha(cP_A-\lambda P_B)$ 一起解两行线性式，得到 (1)。可先在可数稠密时刻及测试上同时成立，再用 (1) 定义连续版本。对任一另取的固定时刻，与零时刻的同一等式保证恢复公式仍然成立。

## 正性与奇数枚张量

更一般地，对每个固定整数 $p\ge2$，
$$
  \boxed{\qquad
     \mathbb E\int_s^t\!\!\int_K
          (\eta_r*\Gamma_h)^p dx\,dh
            \lesssim_{K,p}(t-s)\,r^{1-p}.
                        \qquad}                                      \tag{7}
$$
不必损失 $r$ 的小负幂。取格点上的一份中心 $x$，记
$$
 T_r=\frac1{m_R}\sum_i\eta_r(x-i/R) X_iY_i,\quad
 W=X(f)Y(f),\quad F=\widehat{T_r W}\ge0.
$$
在条件角图上，带非负空间权的同轴磁单项式均值及其两两协方差都非负。Ising 用 Griffiths，圆周把各个余弦乘积写为整数角组合的余弦的非负和，再用 Ginibre。两张条件角图独立，故含两轴的这些单项式之间也成立。这允许下文在一个条件矩内合并多个帽号。

由条件 Hölder，
$$
        F^p\le F\sqrt{\widehat{T_r^{2p-2}}\ \widehat{W^{2p-2}}}.
$$
$|h|\le T$ 时，(4) 前的密度公式给 $L_h\le e^{T\widehat{Z^2}}$，其中 $h\ge0$ 用 $Z=X(f)$，$h<0$ 用 $Z=Y(f)$。对 $L_h F^p$ 作一次 Cauchy，两份因子各留一枚 $F$。再将 $e^{T\widehat{Z^2}}$ 按非负系数展开，逐项合并帽号，得到
$$
      \mathbb E[L_h F^p]
        \le
      \left(\mathbb E[T_r^{2p-1} W e^{T Z^2}]\,
            \mathbb E[T_r W^{2p-1} e^{T Z^2}]\right)^{1/2}.
                                                                    \tag{8}
$$
这里不能直接把两份 $F$ 合并。那样将同时留下两枚张量，它们相互配对要付 $r^{-2}$，在 $p=2$ 就不够。

先固定 $r$ 送格距极限。张量与磁窗有固定高矩界，再取 $T$ 足够小，用次高斯界对指数也有一致可积性，故可代入纯张量的联合高斯多项式极限。具体地，$T_r$ 的极限是 $\alpha\int\eta_r(x-y) X(y)Y(y)\,dy$，以点分裂理解。$\exp(TZ^2)$ 倾斜只给其所属颜色的高斯核加一份有界的秩一核，归一常数有界。

在第一项，$X,Y$ 各有 $2p-1$ 枚内腿和一枚外腿，每色必须有一枚内腿接到光滑外窗，故共至多 $2p-2$ 条内核。各色核的内部配对是一份匹配。以 Hölder 分开两色后只需对两份匹配各积核的平方。牛顿核的平方局部可积，放缩即得第一项 $O_{K,p}(r^{2-2p})$。第二项每色仅有一枚内腿，全部内腿均接到光滑外窗，故为 $O_{K,p}(1)$。这些估计也可在点分裂核上先取共同上界再去掉分裂，所用的仅是每条配对两点的平方积分。对固定 $r$ 的中心积分用[格点张量矩](../../large-charge/tensorhardy.md#结论)的统一界支配，再按时间弱收敛的下半连续性，由 (8) 得 (7)。

取 $p=2$ 即为 (2) 的逐段版本。对任一 $0<\beta<2$，取 $\eta$ 在原点附近严格正，按二进尺度求和得 $\Gamma_h$ 的局部 $\beta$ 阶能量几乎处处有限。使用
$$
    \iint_{x,y\in K,\ |x-y|\le c r}
             \Gamma_h(dx)\Gamma_h(dy)
                  \le C r^3\int_{K^+}(\eta_r*\Gamma_h)^2 dx .
$$
故不给维数小于二的 Borel 集正质量。

同一估计还改进[三种取点](../thickness/point.md#三种取点)的静态无质量结论。跨块的 $M^{XY}$ 取 $h=0$，即有 (7) 的单时刻版本。对两轴在同一块的 $M^{XY}$，不需要 (8) 也可得维数结论。非负性使平滑后的一次空间积分期望有界，条件 Jensen、张量窗及磁窗高矩给 $p$ 次空间积分期望 $O_{K,p}(r^{-p})$。插值给二次上界 $O_{K,p}(r^{-p/(p-1)})$，任取足够大的固定阶，故局部无质量阈值仍由一提至二。$M^X$ 的高矩上界用普通磁窗改为 $r^{-p/2}$，一次积分同样有界，阈值由二提至 $5/2$。当块维数至多二时 $M^X$ 也可用 (8) 的一轴版本直接得 $p$ 次上界 $O_{K,p}(r^{(1-p)/2})$。以上静态版本允许两枚磁窗不同。
