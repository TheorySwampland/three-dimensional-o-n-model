# 同一格点的直连一访、双臂终点和双臂时间

**研究推导，待复核。** 三维最近邻零场，$N=3,4$。在偶周期磁化率端点先取原温度的周期热力学极限，假设 W。用[相对磁表](pair.md)的有效图、宽二荷纪录 $3/2<\rho<2$ 和严格向外幂。需要用到[分离角词及体积窗](../frame/chamber.md#结论)。下述逐点式不必取共同三荷纪录。积分推论在四分量另用[共同纪录](read.md)，三分量只用[局部高矩](../harmonic/fieldclock.md)。

在内盒 $D$ 取 $F=\mathbf1_D/(s^3\sqrt g)$，$g=g_s,\ b=b_s$。所有磁腿都含实际半径。给定任意非负外端 $U$，令 $V(U,F)=1$。$V,C$ 分别是当前图二点及带号磁表。定义单臂的一访行
$$
               B_i=C(U+F-2i)/b ,\qquad i\in D .
$$
对任一非负外端 $P$，直连普通桥 $\mu=\mu^q_{U,P}$，同窗共表双臂 $\Pi$ 从 $U,P$ 各走到 $F$，$M=\|\Pi\|$。设
$$
 \begin{aligned}
       a_i&=\frac{C(U+P-2i)}{2b}=\int (T_i/b)\,d\mu,\\
       m_i&=\frac{C(U+P-i-F)}{2\sqrt g},\qquad
       x_i=\int\frac{T_i^1+T_i^2}b\,d\Pi.
 \end{aligned}
$$
此页 $m_i$ 未除 $M$，按 $d\ell=s^{-3}d\#$ 积分为 $M$。

## 结论

对任一固定 $L>0$，在充分晚的有效图上，
$$
       \boxed{\qquad
           B_i\le L\quad\Longrightarrow\quad
                   a_i+m_i\le C_L x_i .
                    \qquad}                                         \tag{1}
$$
条件只用一根外端。也可单独在不同点交换 $U,P$ 后使用（先把所用的那根调到单臂质量一）。不要求 $V(U,i)/\sqrt g$ 有下界。若另有 $V(U,i)/\sqrt g\ge c>0$，则在同一区域还成立 $x_i\le C_{L,c}(a_i+m_i)$。

## 一次空背景和一次带背景

写 $h_i=V(U,i)/\sqrt g$。由[一访三角](../traceaxis/active.md#换端时的两项)有
$$
        h_i C(2F-2i)
                  \le 4\frac{V(i,F)}{\sqrt g} C(U+F-2i).
$$
右侧第一因子有界，左侧第二因子 $\gtrsim b$，故 $h_i\lesssim B_i$。

按[格点旁的小窗](cap.md#一枚随格点选的近窗)选 $f=f_i\le D_r F,\ D_r\lesssim r^{-3}$。先固定 $r$ 充分小，再取有效极限，使 $p=V(i,f)/\sqrt g$ 在整盒上都充分大。$V(f,F)\lesssim1$，记
$$
             L_i(f)= C(U+f-i-F)/\sqrt g,\qquad
             B_i(f)= C(U+f-2i)/b .
$$
空背景用 $+U,+f,-i,-F$ 的[四标签三角](../../large-charge/labelexchange.md#三角不等式)，结合[非负窗的稳定性](../../xy-cft/endpoint/groups.md#标签多项式)，得
$$
      \sqrt{L_i(f)}\ \ge\
         \sqrt{p}-\sqrt{h_i V(f,F)} .
$$
取 $p\ge 16 h_i V(f,F)+1$，则 $L_i(f)\ge 9p/16$。

第二次用背景 $+U,-i$，四个可变标签为 $+P,+f,-i,-F$。设
$$
        Z_i(f)=\frac{C(U+P+f-F-2i)}{2b}.
$$
有
$$
 \boxed{\qquad
     \left|\sqrt{a_i L_i(f)}-\sqrt{h_i Z_i(f)}\right|
                              \le \sqrt{m_i B_i(f)} .
       \qquad}                                                       \tag{2}
$$
在 $Z_i(f)$ 中，若 $+f$ 接 $-F$，按[普通指定配对](../larger/ordinary.md#背景与普通响应)用 $a_i V(f,F)$ 支付。在其余项将 $f$ 放宽至 $D_r F$，接回两臂的实际一访，故
$$
           Z_i(f)\le a_i V(f,F)+D_r x_i,\qquad B_i(f)\le D_r B_i .
$$
以此代入 (2)，
$$
       \frac{9p}{16}a_i\le
                   \frac p8 a_i+2D_r(h_i x_i+B_i m_i).
$$
由此有 $a_i\le C_L'(x_i+m_i)$。

现在另选一份更靠近 $i$ 的小窗。[保留共同负腿的局部式 (1)](cap.md#局部不等式)只用角词与配对的第一段，取单点集即给
$$
                m_i\le \epsilon a_i+C_\epsilon x_i .
$$
同一推导适用于两个分量数，未用时间高矩。取 $\epsilon C_L'<1/2$，得 (1)。如再给 $h_i\ge c$，直接在 (2) 以 $F$ 作 $f$，$L_i(F)\lesssim h_i+1$，$Z_i(F)\ge x_i$，得到所述反向界。

## 按体积取积分

加上开头所列高矩条件。对任意 $E\subset\{B_i\le L\}$，有
$$
  \boxed{\qquad
      A_E+M_E\le C_L\int(L_E^1+L_E^2)d\Pi
                            \le C'_L \ell(E)^{1/k} M .
     \qquad}                                                        \tag{3}
$$
其中 $A_E=\int L_E d\mu$，$M_E=\int_E m_i d\ell$，$k$ 是足够大的固定奇数。确实由三分量的[第三轴估计](../harmonic/fieldclock.md)在零场取值，或四分量的[子集高矩 (2)](subset.md#结论)，中间的积分至多
$$
                C_k M^{1-1/k}\big[\ell(E)(M+A_E)\big]^{1/k}.
$$
先除以 $M$ 解出 $A_E/M\lesssim_L1$，再代回即得。$M=0$ 时用 (1) 直接成立。

按[单臂时间的小集界](../frame/adjacent.md#结论)，$B_i$ 一次积分一致有界，故给定 $\epsilon>0$ 取 $L$ 足够大，这个集合的补集体积小于 $\epsilon$。与[两份外场的办法](clean.md#结论)相比，(3) 指定了要删去哪一部分，条件可直接由一根单臂在当前图的一访读取。特别若 $A_D/M\to\infty$，则在按直连桥一访选取的位置上，两个端各自对 $F$ 归一后的单臂一访行必须**同时依概率趋于无穷**。这还未排除外端在测量区外时的这种集中。
