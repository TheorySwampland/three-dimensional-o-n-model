# 以非负加边和微移压低两段之间的平方和

**原格定理，研究推导待复核。** 取三维最近邻铁磁 XY 在 $\beta_\chi$ 的[三只周期盒](field.md)任意一只，时间长 $n$ 为大二次幂，另两边各为 $n$ 或 $2n$。场 $h\ge0$ 沿第一轴，$K(i,j)$ 是横向二点，$V$ 是体积，$m=h\chi$ 是本盒实际磁化，$\chi$ 是 $K$ 的行和。令
$$
   q=Vhm,\qquad A=1+A_{n/1024},\qquad A_k=k^3[p_k(0)-p(0)] .
$$
这里 $p_k$ 用立方周期盒，$p$ 是体极限。只要求 $q\le C_0 A$。任取相距至少 $n/4$ 的两组时间层 $B,C$，各保留完整横截面。则
$$
 \boxed{\begin{aligned}
     \Theta&=\chi^{-2}\sum_{i\in B,\ j\in C} K(i,j)^2,\\
     \frac{\Theta^2}{\Theta+q}
          &\lesssim \log(2+A)\left[1+\frac A{\sqrt\Theta}
                                              +\frac{A^2}{n}\right].
 \end{aligned}}                                                       \tag{1}
$$
特别有 $\delta>0$ 使 $\Theta\lesssim A^{1-\delta}$。这是[两段间的平方和](square.md)在压强发散时的严格增益。给定 $\gamma<1$ 使 $A\lesssim n^\gamma$，可以取
$$
      0<\delta<\min\{1/5,(1-\gamma)/(2\gamma)\}.
$$
当 $q=0$ 时可取 $0<\delta<\min\{1/3,(1-\gamma)/\gamma\}$。这里的压强幂由[柱曲率的严格幂](../intersect/stiff.md)及[一次加倍](trace.md#只要求一只柱)得到。全程不假设磁核的尺度律。

## 对齐位移时的加边得分

先限制 $D,E$ 是边长至多 $n/1024$ 的两只坐标小盒，中心时间差落在 $[3n/16,5n/16]$。若有取整误差，可稍加宽这个范围。以 $\theta$ 记 (1) 首行对 $D,E$ 的相同读数。取两盒时间宽度覆盖层数皆至多 $n/1024+1$。由[热迹支付两段](square.md#段的两端)，有
$$
                       \theta\le C A .
$$
实际上两空带长度皆至少 $n/8$，在两条空带端点各留 $g/2$ 步、$g=n/1024$，其余用算子范数。故互信息至多 $2H_h(g)$，再由[有场压强 (1)](field.md)得到上述界。

令 $T_{ij}=K(i,j)/\chi^2$，$i\in D,j\in E$。把第二块作整格位移 $w$，设两块仍不交。记
$$
 \begin{aligned}
   L_w&=\sum_{i\in D,j\in E} T_{ij}
                       (s_i\cdot s_{j+w}-m^2),\\
   a_w&=\sum_{i\in D,j\in E} T_{ij} K(i,j+w).
 \end{aligned}
$$
于是 $a_0=\theta$。由纵向连通二点非负，$E L_0\ge\theta$。且对 $0\le t\le1/2$，有
$$
             \log E e^{t L_w}\le
                       2t a_w+C t^2(\theta+q).                    \tag{2}
$$
为证此式，把 $T$ 和其转置放在 $D$ 和 $E+w$ 之间，其余位置填零，得实对称矩阵 $J$。各行和至多 $1/\chi$，$\|J\|_{\rm HS}^2=2\theta/\chi^2$。以 $K_u,m_i(u)$ 记额外加边 $u J$ 后的横核和磁化。按[有场横核的逐边导数 (1)](../../large-charge/derivative.md)，逐项有
$$
                 \partial_u K_u\le K_u J K_u .
$$
用行和为非负及初始行和等于 $\chi$，得最大行和至多 $\chi/(1-u)$。故 $\|K_u\|\le2\chi$ 且由 Ward 知 $m_i(u)\le m/(1-u)$。又
$$
    \sum_{i,j}J_{ij}\big[K_u(i,j)-K(i,j)\big]
       \le\int_0^u \operatorname{Tr}(J K_v J K_v)\,dv
       \le 8 u\theta.
$$
加边后点积仍至多 $2K_u(i,j)+m_i(u)m_j(u)$。扣掉确定常数 $m^2$ 后，多出的磁化乘积至多 $C u m^2$，全权相加至多 $C u V m^2/\chi=C u q$。沿加边参数积分得到 (2)。

## 两个不同的面对角平移

选 $\sigma_x,\sigma_y\in\{1,-1\}$，使两中心在 $t+\sigma_x x$ 和 $t+\sigma_y y$ 两个模 $n$ 圆周上的投影距离均至少 $n/6$。这是因为两个候选投影之和等于两倍的时间差，其到 $n\mathbb Z$ 距离至少 $3n/8$，故至少有一个投影距离达到 $3n/16$。取
$$
              w(u,v)=u(e_t+\sigma_x e_x)+v(e_t+\sigma_y e_y),
                \qquad |u|,|v|\le N=\lfloor c_0 n/8\rfloor
$$
并把[联合测试位移](shift.md#一次移动)的 $c_0$ 减小至充分小的绝对常数。固定一坐标时另一坐标的两块仍满足该处的间距。

有
$$
       \frac1{N^2}\sum_{|u|,|v|\le N}a_{w(u,v)}\lesssim 1 .          \tag{3}
$$
事实上对每对 $i,j$，更新后的时间差在 $[n/8,3n/8]$ 内，且两横向位移标签不重复。$K$ 在固定横向位移时随时间差从零至 $n/2$ 不增。用过整层或半整层的坐标反射，同侧比较的证明见[保留纵场的折叠](../column/plane.md#正场核的一层行和)。周期时取反射的两道相对切面，成对边和单点场成对展开，横跨两道半整层的自镜像边均只多同一个偶权。这里没有对周期盒用斜面的同侧比较。故每一项 $K(i,j+w)$ 至多是同样横向位移下时间从零至 $n/8$ 的均值。对 $u,v$ 求和至多为 $C\chi/n$。再用 $\sum T_{ij}\le V/\chi$、$N\asymp n$，得 (3)。

## 截断后一起移动

固定 $0<t\le1/4$，取测试
$$
       F=\min\{e^{t L_0},e^{C_1 A}\},
        \qquad f(u,v)= E\min\{e^{t L_{w(u,v)}},e^{C_1 A}\}.
$$
移动中加边权 $T$ 不重新计算。在原位用 (2) 于 $2t$，由 $\theta+q\lesssim A$，取 $C_1$ 足够大则截断损失至多 $1/2$。故
$$
              \log f(0,0)\ge t\theta-\log 2 .
$$
另一方面，由 (3)，除至多 $C N^2/\theta$ 个点外均有 $a_w\le\theta/8$。在这些好点上按 (2)，
$$
              \log f(u,v)\le t\theta/4+C_2 t^2(\theta+q).
$$
每个坐标单独移动都可应用[整块联合测试 (1)](shift.md#一次移动)，无论 $T$ 的秩多大，复盘上界都是 $e^{C A}$。由[两次格点插值 (3)](shift.md#允许漏掉少数格点)，
$$
        \tfrac34 t\theta\le C_2 t^2(\theta+q)
           + C\log(2+A)\left[1+\frac A{\sqrt\theta}
                                                    +\frac{A^2}n\right].
$$
以 $t=c\theta/(\theta+q)$、$c>0$ 足够小，得到 (1) 对小盒的结论。

## 扩展至所有相距四分之一周期的位置

按时间平移不变性及横向平移不变性，每个相对位移在两段中计入的有序位置对至多为 $V$。用坐标反射将任意时间差在 $[n/4,n/2]$ 的平方项放大至时间差在 $[n/5,n/4]$ 的这些项的平均值，改变计数只损绝对常数。因此只须控制时间差在 $[n/5,n/4]$ 内、第一点可处于任意层的和。将两点所在空间周期盒分别按三坐标等分为固定个数的边长 $\le n/1024$ 的小盒。只保留两个时间坐标某处具有该时间差的盒对，选定方向后中心满足上文所需的区间。总和至多为这些固定多个小盒对的和，其中最大的一对 $\theta$ 控制 $\Theta$ 的固定比例。故 (1) 成立。

当 $q\lesssim A$，用 $\Theta\lesssim A$。若右侧由 $A/\sqrt\Theta$ 项控制，得到 $\Theta\lesssim (A^2\log(2+A))^{2/5}$。由 $A^2/n$ 项控制时得到 $\Theta\lesssim A\sqrt{(A/n)\log(2+A)}$。当 $q=0$，左侧直接就是 $\Theta$，得到文首所列另一组幂次。
