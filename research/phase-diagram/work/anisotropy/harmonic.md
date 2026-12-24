# 不可和时的二至四次谐波下界

**研究推导，待复核。** 取三维最近邻各向同性球面铁磁 $N=3,4$，沿 $X$ 方向加齐次场 $h>0$，$Y$ 与 $X$ 正交。记
$$
    c_k(h)=\langle (X_0+\mathrm i Y_0)^k\rangle_h,\qquad
    M=c_1,\qquad A=c_2,\qquad \chi=M/h .
$$
先用偶环面，继而取正场体极限。这里 $\chi$ 是正场单个横向分量的磁化率。$c_k$ 都是实数，$A$ 也等于 $(N\langle X_0^2\rangle_h-1)/(N-1)$。

若 $\beta\in\mathcal D_N$，则有
$$
 \boxed{\qquad M^2 A c_3 c_4\ge c h^5,\qquad 0<h\le1 .\qquad}          \tag{1}
$$
特别地，
$$
 \boxed{\begin{aligned}
           c_3 &\ge c h^{5/3}M^{-2/3},\\
           A   &\ge c h^{5/6}M^{1/6}\ge c' h^{10/11}.
 \end{aligned}}                                                      \tag{2}
$$
常数在正紧逆温区间上一致。这也恢复 [弱场幂次下界](../disorder/charge.md#从周期磁化率到下界) 的 $M\ge c h^{5/11}$。在 $\beta\in\mathcal D_N$ 时，正场造成的单点平方增量与正场每点增压之比至少为 $c h^{-1/6}$。增压至多为 $h M$，而零场周期单点平方为 $1/N$。

## 改变场强的两个界

在有限偶环面，$c_0=1$。由配对图非负及场腿的直接连接，$c_k>0$，见 [不同开链比较](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)。令 $r_k=c_k/c_{k-1}$。对 $0<h'\le h$ 有
$$
 \begin{gathered}
    M=r_1\ge r_2\ge r_3\ge r_4,\qquad
       \frac{h'}h\,r_k(h)\le r_k(h')\le \frac h{h'}\,r_k(h),\\
             \frac{M(h')^2-A(h')}{(h')^2}
                  \ \ge\ \frac{M(h)^2-A(h)}{h^2}.                     \tag{3}
 \end{gathered}
$$
这些界在任意有限铁磁图、$N\ge2$ 的各向同性模型上也成立。这里只用前四个比值，但比值比较对每阶都适用。

为说明符号，记 $z_j=X_j+\mathrm iY_j$，令 $Z(p,q)$ 是加源 $p\cdot z+q\cdot\bar z$ 后的配分。用 [两荷源的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用) 以及 [同号齐次化](../../../ising-to-o-n/work/non-gaussianity/traceaxis/pole.md#一个带任意纵向背景的三阶符号)。具体地，先在逼近多项式上把 $q_j$ 换成 $1/y_j$，再乘以足够高的 $\prod_j y_j^{m_j}$。所得为齐次实稳定多项式，系数非负。对 $p_0$ 求任意次偏导也有相同性质或恒零。取足够靠后的逼近，所需的有限个偏导在正点严格正。

在严格正的 $p,q$ 上令
$$
             R_k(p,q)=
              \partial_{p_0}\log\big(\partial_{p_0}^{k-1}Z(p,q)\big).
$$
由实稳定的二阶符号，$R_k$ 对各 $p_j$ 不增、对各 $q_j$ 不减。为见二阶符号，可在齐次稳定式的正点沿两个非负方向 $d,w$ 考察 $D_w\log Z(x+s d)$，此处暂以 $Z$ 表示齐次式或其偏导。上半平面中该函数虚部非正，在零点附近取 $s=\mathrm i\epsilon$ 即得 $D_d D_w\log Z\le0$，方向有零坐标时先作严格正扰动。换回 $q$ 时导数反号，额外单项式在 $p_0$ 微分下已消失。传极限即得所需单调性。特别在同一位置取两次导数，得 $R_{k+1}\le R_k$。正负总荷平衡给
$$
             R_k(t p,t^{-1} q)=t^{-1}R_k(p,q).
$$
令 $p=q=(h/2)\mathbf1$，取 $t=h'/h$ 和倒数，用逐坐标比较得到 (3) 中的两侧比值界。这里未假定比值本身随物理场不减。

最后 $-\partial_{p_0}^2\log Z$ 对正源 $p$ 逐项不增，由所引 [三阶符号 (2)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/pole.md#一个带任意纵向背景的三阶符号) 在独立正背景上的证明即得。直接把 $p=(h^2/2)\mathbf1,q=\mathbf1/2$ 代入，由总荷平衡，这个量恰是 $(M^2-A)/h^2$，证毕。

## 允许第三、四个比值上升

以下在同一个有限环面上做，始终用该环面的读数。由 [反向前缀与正场削弱 (2)](../disorder/charge.md#有限图估计)，再用 (3)，
$$
     0\le \delta=\frac{\chi(h/2)}{\chi(h)}-1
       \le C\frac{c_3^{4/5} c_4^{1/5}}{hM}
       = C\frac{r_2}{M}\,\chi r_3 r_4^{1/5}.
                                                                        \tag{4}
$$
设 $E=\chi r_3 r_4^{1/5}$。只要 $E\le1$，(3) 末式和 (4) 蕴含
$$
 \begin{aligned}
       \chi(h/2)&\le(1+C E)\chi(h),\\
       4 A(h/2)&\le A(h)+M(h)^2(2\delta+\delta^2)
                                        \le (1+C E)A(h),\\
       r_2(h/2)&\le \tfrac12(1+C E)r_2(h).
 \end{aligned}                                                        \tag{5}
$$
中间用了 $M r_2=A$，末行用 $\chi(h/2)\ge\chi(h)$。

固定起始场 $h$，下标 $j$ 表示 $h_j=2^{-j}h$ 处的读数，初值写作 $\chi,a,b,d$，分别为 $\chi,r_2,r_3,r_4$。若在 $0\le j\le n$ 有
$$
                \chi_j\le2\chi,\qquad r_{2,j}\le 2^{1-j}a ,
$$
则即使第三、四个比值取 (3) 允许的最快上升速度，也有
$$
 \begin{aligned}
     \sum_{j=0}^n E_j
       &\le C\chi d^{1/5}\sum_{j\ge0}
                    2^{j/5}\min(2^j b,2^{-j}a)\\
       &\le C'\chi\, a^{3/5} b^{2/5} d^{1/5}.
 \end{aligned}                                                        \tag{6}
$$
最后一行在 $2^{2j}=a/b\ge1$ 两侧分别求几何和。若
$$
                 \chi\, a^{3/5} b^{2/5} d^{1/5}\le\epsilon
$$
且 $\epsilon$ 取足够小，则 (6) 使所有 $E_j\le1$，由 (5) 连乘，归纳假设延伸至 $n+1$。故 $\chi(0+)\le 2\chi(h)\le 2/h$。

## 周期极限

有限环面上的 $\chi(0+)$ 等于零场周期点积磁化率除以 $N$。沿后者发散的共同子列，对每个固定 $h>0$，充分大的体积必有 $\chi a^{3/5}b^{2/5}d^{1/5}>\epsilon$。五次方化简就是 (1)，可直接用 [正场选态](../../../ising-to-o-n/work/continuity/face.md) 取局部极限。由 $A c_4\le c_3^2$ 和 $M c_3\le A^2$，得 (2) 首行及次行第一步。最后用 $A\le M^2$ 先解出 $M\ge c h^{5/11}$，再代回。

从 (2) 到弱易轴有序还有一步。这里下估的是各向同性模型的平方增量，等于正场增压对易轴参数在零处的导数的有限体积极限。若已加单点易轴，正负荷平衡不再成立，且 $A(0+)$ 可不为零。不能将 (5) 沿该参数直接迭代。
