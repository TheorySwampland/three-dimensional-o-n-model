# 质量为零时热磁二点不能比一个固定幂更快

**条件定理，研究推导待复核。** 在[临界投影取等传给升温](../radial/purity.md)的全部条件下，用该页同一份临界磁共形场，$1/2<\Delta<1$。取真实齐次升温 $b_R(t)=\beta_\chi-t/T_R$ 的共同极限，$0\le t\le t_0<\infty$，并记
$$
       \mu=\mathfrak m(t)=\lim_R Rm_{\rm ax}(b_R(t)),\qquad
       G_t(r)=\mathbb E[\Phi_t(x)\cdot\Phi_t(0)],\ \ |x|=r>0 .
$$
这里 $G_t$ 用同一临界磁单位，全空间，包含两个颜色。取[局部误差](../radial/thermal.md#局部误差严格优于一次)允许的 $1<p<\min(2\gamma,3-d_0)$。对于任意
$$
             0<\theta<p-1,\qquad
                a=2+\frac{2-2\Delta}{\theta}
$$
均有下界
$$
     \boxed{\qquad
           G_t(L)\ge c L^{-a}\qquad
                (L\ge1,\ \mu L\le1) .
            \qquad}                                                 \tag{1}
$$
可在所述剂量紧段用一个 $c>0$。常数可依赖临界场及投影、$\theta,p$ 等输入。把 $\mu L\le1$ 换成 $\mu L\le A$ 时允许 $c$ 再依赖固定 $A$。这给出[可见谱底等号](../radial/purity.md#热磁场在原格质量尺度上可见)之外的定量限制。一般 $a$ 可很大，以下不由有限总磁化率直接推出正质量。

## 在远处读磁包的误差

按[磁包的真空逼近 (2)–(8)](../radial/purity.md#固定磁腿数的任意精度制备)，可取一套固定的磁多项式核 $J_{h,i}$，使 $0<h\le h_0$、$L\ge1$ 时
$$
       \|[j_0(L,\mathbf0)]-[J_{h,0}(L,\mathbf0)]\|_t^2
                                    \le C h^\theta L^{-3}.          \tag{2}
$$
$h$ 是欧氏磁包半径。两边的向量在热态平面反射空间，法向流反射有负号。为给出 $L$ 的一致性，回顾该页参数。磁包最高腿数 $q$ 固定，可在临界作任意精度 $A'$ 的有限差分。令 $h=s^{1+\epsilon}$，取 $\epsilon>0$ 充分小，再取 $A'$ 足够大，使
$$
        b=\min(2A'\epsilon,p-(4+6q)\epsilon)>1+(1+\epsilon)\theta .
$$
则该页 (8) 给整份差向量的两种正质量测度在 $[0,1/s]$ 上的和至多 $C s^{b-1}$。法向谱在 $M$ 固定时的三维正能量积分，用 $E=\sqrt{M^2+|\mathbf k|^2}$，两类均至多
$$
                C\int_{\mathbb R^2}e^{-2LE}E\,d^2\mathbf k
                 =C'\int_M^\infty u^2 e^{-2Lu}\,du\le C'' L^{-3}.
$$
余下 $M>1/s$ 时，先留高度 $1/2$，其余热隙付 $e^{-L/s}$。在高度 $1/2$ 两份向量平方范数至多为 $h$ 的固定反幂，磁包用有限个磁腿的 Wick 配对即可。指数同时吸收 $L^3$ 与 $h$ 的任意固定反幂。得 (2)。

当 $\mu L\le1$，由[真实轴向流的逐距离下界 (1)](../thermal/rate.md#逐距离及谱权)在距离 $2L$ 有
$$
                   \|[j_0(L,\mathbf0)]\|_t^2\ge c_1 L^{-4}.
$$
先固定 $L$ 取原格极限，常数对以上所有 $L$ 相同。取 $h=c_2 L^{-1/\theta}$，其中 $c_2$ 固定充分小，使 (2) 右边至多 $c_1 L^{-4}/4$。于是
$$
                     \|[J_{h,0}(L,\mathbf0)]\|_t^2
                                         \ge c_1 L^{-4}/4.        \tag{3}
$$

磁包按内部行列式变换，均值为零，只有偶腿。将其反射自配对按磁词逐项去真空，使用[跨组 Wick (1)](../../../ising-to-o-n/work/os/cluster.md#结论)，每项至少有两条跨组边。令 $h_0\le1/2$，两组距离至少 $2L-2h\ge L$。跨组边的磁核至多 $G_t(L)$，由正时间谱单调。其余配对即使全部用临界 $C|x-y|^{-2\Delta}$ 上盖，也至多 $C h^{-2\Delta}$，因为磁包的每个核紧支在互离的内部坐标上，原格 Ginibre 允许把热二点增至临界。每腿自带 $h^\Delta$，两磁包共付 $h^{-4}$。因此
$$
                  \|[J_{h,0}(L,\mathbf0)]\|_t^2
                               \le C h^{4\Delta-4}G_t(L)^2 .
$$
与 (3) 合并即得 (1)。这里未要求磁包只含两个磁腿，也未要求热态共形。

## 一个有限阶位移矩或一批非零频率

记 $d\nu_t(x)=G_t(|x|)\,d^3x$。没有原点接触，由临界磁核上界即可。对任一固定 $q\ge0$ 满足 $3+q\ge a$，
$$
       \boxed{\qquad
         \mathfrak m(t)>0
          \ \Longleftrightarrow\
                       \int |x|^q\,d\nu_t(x)<\infty
          \ \Longleftrightarrow\
                   \liminf_{L\to\infty} L^a G_t(L)=0 .
            \qquad}                                                \tag{4}
$$
正质量时用正谱及 $G_t(1)\le C$ 得指数尾。反过来用 (1) 即可，等幂时位移矩至少对数发散。更具体地，对 $0<\mu<1$，该矩至少为 $c\int_1^{1/\mu} r^{2+q-a}dr$。同一远距检验也可在两份固定正磁窗上做，支撑在单位球中、中心距 $L$，将二点上下夹在相应常数乘 $G_t(L\mp2)$ 之间即可。

也能只用有限个**非零**动量的差商检验。写 $\widehat\nu_t(\mathbf p)=S_t(|\mathbf p|^2)$，对非负整数 $k$ 取 $2k+3>a$，固定 $0<d_0'<\cdots<d_k'$。定义
$$
         B_k(u)=(-1)^k\sum_{j=0}^k
           \frac{ S_t(d_j' u^2)}{\prod_{i\ne j}[(d_j'-d_i')u^2]},
           \qquad u>0,                                             \tag{5}
$$
其中分母表示 $\prod_{i\ne j}[(d_j'-d_i')u^2]$，空积为一。则
$$
   B_k(u)\ge c\,u^{a-3-2k}\quad(\mu\le u\le1),\qquad
   \mathfrak m(t)>0\ \Longleftrightarrow\
           \liminf_{u\downarrow0}u^{3+2k-a}B_k(u)=0 .               \tag{6}
$$

确实，纯磁空间的正能量标量谱给
$$
     G_t(r)=\frac1{4\pi r}\int_0^\infty e^{-Mr}\,d\sigma_t(M),
            \qquad S_t(z)=\int_0^\infty\frac{d\sigma_t(M)}{z+M^2}.
$$
这里 $\sigma_t$ 是质量测度。由[共同真空重构](../insertion/strong.md)可在 $M$ 轨道上取不变面积 $d^2\mathbf p/((2\pi)^2\,2\sqrt{M^2+|\mathbf p|^2})$，正时间传播直接给第一式。原点动量的真空常数由临界上盖排除。因 $G_t(r)\lesssim r^{-2\Delta}$，将第一式乘 $r^2e^{-r}$ 积分可得 $\int(1+M^2)^{-1}d\sigma_t<\infty$，故按三维 Yukawa 核 Fourier 变换得第二式，无需减除。也可用[格点轴谱到质量谱 (3)](../../../ising-to-o-n/work/non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)。

对 Stieltjes 核取差商有
$$
        B_k(u)=\int\prod_{j=0}^k (M^2+d_j'u^2)^{-1}d\sigma_t(M)
          \ge c_k u^{-2k-2}\int e^{-M/u}d\sigma_t(M).
$$
末式只用 $x\ge0$ 上 $\prod_j(x^2+d_j')e^{-x}$ 有界。最后一积分等于 $4\pi G_t(1/u)/u$，由 (1) 得 (6) 的下界。$\mu>0$ 时谱支撑在 $[\mu,\infty)$，故 $B_k(u)$ 在原点有界。整个判据不需要预先定义 $S_t(0)$。

## 一条全格距热曲线的特例

若再有[磁热曲线的放缩律](../thermal/hot.md#同一原列的结论)，$T_R$ 正则变化指数 $y>0$，全格距共同极限唯一，以临界磁单位计，则 $G_t(1)=t^{2\Delta/y}G_1(t^{1/y})$。因而有任意一份正质量剂量，等价于
$$
                \liminf_{t\to\infty}t^{(a-2\Delta)/y}G_t(1)=0.
$$
此处只用剂量一时的 (1)，不需要其常数对无穷剂量一致。若只给稀疏格距列，仍可用 (4) 和 (6)，不能据单列宣称最后这份放缩律。
