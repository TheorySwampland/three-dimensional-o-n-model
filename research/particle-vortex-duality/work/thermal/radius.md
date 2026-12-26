# 整数谐波的逐点欧氏率及键流的任意角片

**研究定理，推导待复核。** 三维最近邻零场 XY，无序侧全格自由态。写 $m=m_{\rm ax}(b)>0$，$G_q(x)=\mathbb E\exp(iq(\theta_x-\theta_0))$，$q$ 为正整数，$g_q(n)=G_q(n e_1)$。$G_1=G$。以下用的是格步一，$x$ 是格位移。

## 从一轴到所有实际位移

取任意序列 $q,b,x$，记 $h=q m\to0$，$H=h|x|\to\infty$。给正数 $u$ 用于单端归一。若存在整数 $j\ge1$，$j=o(|x|)$，使
$$
       g_q(2j)/u^2\le e^{o(H)},\qquad
    g_q(\lceil c|x|\rceil)/u^2\ge e^{-cH-o(H)}
                              \quad\text{对每个固定 }c>1,
$$
则有
$$
            \boxed{\qquad
                  -H^{-1}\log\left(G_q(x)/u^2\right)\to1 .
                    \qquad}                                       \tag{1}
$$
各格的 $q$ 可以不同。特别 $u=1$ 时首个条件自动成立。假设没有在 $g_q$ 的真实指数率之外要求统一的幅度定标。

取 $F=e^{-iq\theta_0}/u,G'=e^{iq\theta_0}/u$，各方向近镜面范数乘积都是 $g_q(2j)/u^2$。由[原格欧氏上界 (1)](isotropy.md)得对数下极限。对下盖，反射及坐标置换使 $x$ 非负、第一坐标最大，取子列使 $x/|x|\to v$。对任一 $c>1$，取 $N=\lceil c |x|\rceil$。球面上存在非空小片，连同固定邻域 $\mathcal O$ 满足
$$
                           y_i>v_i/c,\qquad i=1,2,3 .
$$
取正小量扰动 $v$ 使各坐标正，再归一即可。第一坐标有固定正下界。

由[角片下界 (5)](isotropy.md#从一个实开集传回格轴)，对每个 $\delta>0$，在 $z/N\in\mathcal O$ 有某个 $G_q(z)/u^2\ge e^{-(1+\delta)h N}$。所有这些 $z_i\ge x_i$，故[任意整数谐波的同侧反射比较 (1)](../../../ising-to-o-n/work/infrared/reflection.md)逐坐标给 $G_q(x)\ge G_q(z)$。送 $\delta\downarrow0,c\downarrow1$ 得 (1)。

## 单磁的两个同时极限

* **无柱条件。** 若 $m\to0$、$m|x|/\log(1/m)\to\infty$，则
$$
                       \frac{-\log G(x)}{m|x|}\to 1 .              \tag{2}
$$
取 $q=u=1$。用[格轴的多项式下界](../mass/annulus.md#下限和可用的上界)给 $g(n)\ge c n^{-2} e^{-mn}$ 于 $mn$ 足够大时，其中[整层谱的原子](../mass/inversion.md#整层谱的原子)至少为一。$\log n=O(\log(1/m)+\log(mn))=o(mn)$，故 (1) 适用。等价地也可由[静止附近原格谱权](moving.md#静止点和两次选择)取任意固定相对能量窗再缩窗。
* **磁质量可见的列。** 取 $R\to\infty,\ Rm\to\mu\in(0,\infty)$，磁单位 $v_R$ 满足 $X_b(R)\lesssim R^3v_R^2$，分离磁二点有非零标度极限，其可见质量 $M=\mu$。则只需 $|x|/R\to\infty$，无需限制 $R$ 与 $|x|/R$ 的相对速度，有
$$
          \boxed{\qquad
             \frac{-\log(G(x)/v_R^2)}{|x|/R}\to\mu .
            \qquad}                                                \tag{3}
$$

说明 (3)。取 $j=\lceil R\rceil$，轴上 $g(2j)\le C v_R^2$ 由[坐标压缩和盒和](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)。任给 $\epsilon>0$，可取正时间的紧支磁窗 $f$，在支撑距零面有正隙时仍满足反射谱在 $[\mu,\mu+\epsilon]$ 有正权。这由单磁空间的定义及谱投影稠密性，允许 $f$ 带号。沿轴正移 $\tau>0$ 后其极限自配对至少 $c_\epsilon e^{-(\mu+\epsilon)\tau}$。原格配对按位置取绝对值，由坐标压缩不超过 $C_f g(\lfloor\tau R\rfloor)/v_R^2$。故
$$
         \liminf_R g(\lfloor\tau R\rfloor)/v_R^2
                              \ge c'_\epsilon e^{-(\mu+\epsilon)\tau}.
$$
先固定足够大的 $\tau>3$，再用格点正谱的对数凸性。从 $2j$ 和 $\lfloor\tau R\rfloor$ 外推，对任意 $n/R\to\infty$ 有
$$
      \limsup_R\frac{-\log(g(n)/v_R^2)}{n/R}
           \le \frac{(\mu+\epsilon)\tau+\log(C/c'_\epsilon)}{\tau-2}.
$$
令 $\tau\to\infty,\epsilon\downarrow0$，(1) 的轴下界成立。故 (3) 得证。这里没有先把远距与格距的极限交换。

## 任一整数点荷都读到完整扇区的轴率

固定格温 $0<b<\beta_\chi$ 及正整数 $q$。则
$$
             \boxed{\qquad
            -\lim_{n\to\infty}n^{-1}\log g_q(n)=q m .
                     \qquad}                                      \tag{4}
$$
虽然[完整荷扇区](../mass/limit.md#不借用粒子极点的谱底)已有此底值，用在单点仍需说明可见性。

轴向正谱给左侧存在，记为 $d_q$，且 $d_q\ge q m$。取时间零平面上互异的 $q$ 点 $u_1,\ldots,u_q$。令 $C_u(n)$ 为这些点每点一荷的词与其时移 $n$ 的共轭自配对。把单荷表逐一沿时间零面及其时移上的固定有限路径移到各自的原点。令 $S$ 为实施这些移动的整数边流，路径总长度及重数固定，与 $n$ 无关。由净流配分中的整数平移，
$$
      g_q(n)\ \ge\
       c_{b,u}(1+n)^{-C_u}
          \left(C_u(n)-C_{b,u}e^{-c n\log n}\right).
$$
事实上先限于路径上每条边的净量绝对值至多 $n$。此时从 $I_l(b)$ 换到 $I_{l+S_e}(b)$ 的比至少为 $c_{b,u}(1+n)^{-|S_e|}$，直接由 Bessel 非负级数首项和全和的共同倍数界得到。删去的部分只需一枚路径边超过 $n$，固定该边的整数值再求和，余项是删边图的一个角色积分，其模不超过删边真空配分，分母为原图真空。故只付这条边的 Bessel 尾。可先在有限盒证明，再取全格。

由该比较，$C_u$ 的正谱支在 $[d_q,\infty)$。其零时值为一，故 $C_u(n)\le e^{-nd_q}$。现在固定 $n$，将各 $u_i$ 相互移远，由跨组配对聚簇得 $g_1(n)^q\le e^{-nd_q}$。令 $n\to\infty$ 证明 (4)。

于是无柱假设下还有
$$
    \boxed{\quad
     \lim_{q m\downarrow0}\limsup_{|x|\to\infty}
         \left|\frac{-\log G_q(x)}{q m |x|}-1\right|=0 .
         \quad}                                                     \tag{5}
$$
内层固定 $q,b$；外层允许两者都变。否则逐项在每个固定 $q,b$ 上选一个足够远的坏点，使 $q m |x|\to\infty$，并使 (4) 的轴比在 $n\ge |x|$ 上误差小于外层序号的倒数。对这些点用 $u=j=1$ 的 (1) 即得矛盾。这个论证没有给任意增长 $q$ 的统一入窗尺度。

## 键流不要求任意斜点定号

令
$$
 D_i(x)=\mathbb E_b[j_i(0)j_i(x)],\qquad
             j_i(y)=b\sin(\theta_{y+e_i}-\theta_y).
$$
对任一 $\epsilon>0$、充分小 $m$ 及全部 $x$ 有
$$
                      |D_i(x)|\le C_\epsilon e^{-2(1-\epsilon)m|x|}.
$$
由[欧氏上盖](isotropy.md)取 $j=2,h=2m$。任取非空球面开片 $U$，以及 $N\to\infty,\ m\to0$ 满足 $mN/\log(1/m)\to\infty$。对每个 $\eta>0$，在
$$
              x/|x|\in U,\qquad ||x|-N|<\eta N
$$
内至少存在一枚 $x$ 满足 $|D_i(x)|\ge e^{-2(1+\eta)mN}$。

取所选片内一个更小的开片，使某一有向轴坐标有严格正下界。以该轴为第一轴，原格的轴值无论是法向还是切向，绝对值均由[轴谱的多项式下界 (2)](../bound/window.md)保证是 $e^{-2mN+o(mN)}$，只须对任意固定相对容差先送 $mN/\log(1/m)\to\infty$。故[角片结论 (5)](isotropy.md#从一个实开集传回格轴)适用。实 $N$ 可先取整再用更小容差。这里没有把角片的最大值改成指定点值，也不由此声称任意给定连续格距聚点保留谱权。
