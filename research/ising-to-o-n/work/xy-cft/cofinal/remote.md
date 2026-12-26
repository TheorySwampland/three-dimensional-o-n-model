# 远隔时间带之间的真实二荷总量有原格半径幂增益

**原格定理，研究推导待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，取[有场反射缝](field.md)的三只周期盒任意一只，时间周期 $n$ 是充分大的二次幂。$h\ge0$ 为齐次纵场，$K=K_h$、$\chi=\chi_h$、$m=m_h=h\chi$ 取自这只周期盒，$V$ 为其体积。假设
$$
       q=V h m\le C_0 A,\qquad
       A\ge1+A_{n/1024},\qquad A\le C_0 n^\gamma,\qquad 0<\gamma<1 ,
$$
其中 $A_l=l^3[p_l(0)-p(0)]$ 是零场立方压强余项。$A$ 允许放大，如取到当前尺度为止的全部二进纪录加一，由[严格次一次幂](gain.md)仍有这样的 $\gamma$。用到的量为
$$
     S_x=\sin(2\theta_x),\qquad
     B_x(y,z)=W(xy\mid xz),\qquad
     D_{BC}=\sum_{x\in B,\ y\in C}\langle S_x S_y\rangle_h .
$$
$W$ 只保留标记的两对都真实直配。取两组时间层 $B,C$，彼此时间距离至少 $n/4$，每层可任取子集。则存在固定 $\delta>0$，使
$$
 \boxed{\qquad
     4\sum_{x\in B,\ y\in C}B_x(y,y)
          \ \le\ D_{BC}\ \le\ C_1 n^{-\delta}\chi^2(A+q).
       \qquad}                                                        \tag{1}
$$
特别在压强纪录任意慢地发散时，仍得到关于**格点半径**的严格幂。证明用[热迹的平方和](square.md)、[联合位移](shift.md)和[小窗访问](bridge.md)。不需要 $W$ 所指的全格距磁场收敛假设。

## 为横向核保留平方和单位的微移

先取坐标 $v=(t,x_1,x_2)$ 和 $k(v)=K(0,v)$，定义
$$
   \mathcal I=[n/5,n/4],\qquad
   \mathcal J=[3n/16,5n/16],\qquad d=\lceil C_2(A+\log n)\rceil .
$$
区间按格点取值。对任意 $s\le n^\lambda$、$\lambda<1-\gamma$ 和 $|w|_\infty\le2s$，
$$
  \left(\sum_{t\in\mathcal I,\ x_1,x_2}|k(v+w)-k(v)|^2\right)^{1/2}
   \le C (sd/n)
          \left(\sum_{t\in\mathcal J,\ x_1,x_2}k(v)^2\right)^{1/2}
        +n^{-40}.                                                    \tag{2}
$$
这里给出移位过程，避免用零场裸上界支付小的平移误差。

将 $\{t\in\mathcal I\}$ 覆盖以有界个边长 $\epsilon n$ 的小盒。在每一盒中心按[两个面对角](gain.md#两个不同的面对角平移)选 $\sigma_i=\pm1$，使 $t+\sigma_i x_i$ 到 $n\mathbb Z$ 的距离至少 $n/6$。在小盒的四倍放大内仍有 $t\in\mathcal J$、两个斜投影距离至少 $n/8$。依次考虑基方向
$$
     u=e_t,\quad e_t+\sigma_1 e_1,\quad e_t+\sigma_2 e_2.
$$
对每个这样的方向及四倍盒内任意 $v$，$j\mapsto k(v+ju)$ 在 $|j|\le c_0 n$ 的格点有共同全纯延拓，复盘上界为 $e^{C A}$。面对角用[整块位移 (1)](shift.md#一次移动)，正坐标用同样的单步层转移。后者的 $P$ 不需要交替半步和末端酉平移，保留 $g=n/1024$ 个整步的迹由周期压强单调性控制。由 Cauchy 导数公式和实向积分表示有限差分，直到 $d$ 阶，均有
$$
           |\nabla_u^j k(v)|\le e^{C A} (C d/n)^j,
       \qquad \nabla_u f(v)=f(v+u)-f(v).
$$
因 $d=o(n)$，各积分位置均可留在半个复盘内。

取离散截断 $b$ 支于三倍盒，二倍盒上等于一，$0\le b\le1$，且 $\|\nabla_u^j b\|_\infty\le(C_\epsilon d/n)^j$ 对 $j\le d$ 成立。具体地用边长 $5\epsilon n/2$ 的盒指示函数沿 $u$ 卷积 $d$ 次，各次用 $[-L,L]$ 的格点均匀概率，$L=\lfloor\epsilon n/(16d)\rfloor$。每阶差分作用在不同因子上，各付 $2/(2L+1)$ 的 $\ell^1$ 费用。由离散乘积公式，
$$
         \|\nabla_u^d (b k)\|_2
             \le C n^{3/2}e^{C A}(C_\epsilon' d/n)^d .
$$
在整个周期盒作 Fourier 分解。$\nabla_u$ 的乘子模超过 $L_0 d/n$ 的部分，其 $\ell^2$ 范数至多 $C n^{3/2} e^{C A}(C_\epsilon'/L_0)^d$，先取 $L_0$ 足够大，再取 $C_2$ 大，此数至多 $n^{-50}$。余下频率上的一次差分范数至多 $(L_0 d/n)\|b k\|_2$。每个 $w$ 由上列整数基用 $O(s)$ 步走到，各中间位置仍在二倍盒。按步相加，再将固定多个小盒相加，得 (2)。

## 将两端同点的切口换为普通桥上的一访

由 $h m\le Cn^{\gamma-3}$ 及只留单点的 $m\ge c\min(h,1)$，充分大时有 $h\le n^{-1}$。故可选[小窗访问 (1)](bridge.md)中 $\lambda<1-\gamma$ 及其 $s$。下文 $p$ 取充分大的固定偶数，该处的增益记为 $n^{-\delta_0}$。对壳 $D_x$ 内的 $z$ 记等权平均为 $\operatorname{av}_{z\sim x}$，其权在 $x,z$ 对换时不变。

[指定两条腿 (4)](../arm/pairing.md#一枚访问点)和[换一个中间端 (3)](../amplitude/face.md#通过一个中间端换位)对任意 $f,g\ge0$ 给出
$$
 \begin{aligned}
       B_x(f,g)&\le K(x,f)K(x,g),\\
       B_x(f,g)&\le
           2\frac{K(x,g)}{K(x,z)} B_x(f,z)
          +2\frac{K(x,f)}{K(x,z)} B_x(z,g).
 \end{aligned}                                                       \tag{3}
$$
这里仅引有限图式，后式直接由前一引用中 $K(x,\cdot)K(x,\cdot)^{\mathsf T}-B_x\succeq0$ 得到。对任意 $x,y$ 的同点切口，先在 (3) 取 $f=g=y$ 再平均，即有
$$
  B_x(y,y)\lesssim a_s^{-1}\operatorname{av}_{z\sim x}
                                      K(x,y)B_x(y,z).
$$

以下用 $\sum_{\mathcal I}$ 表所有时间差 $t_y-t_x\bmod n$ 落在 $\mathcal I$ 的有序点对；$\sum_{\mathcal J}$ 类似。记 $L^2=\sum_{\mathcal J} K(x,y)^2$。由[两段热迹 (1)](square.md#段的两端)有 $L^2\lesssim\chi^2 A$，只须把两端时间各分成固定多个短段，每对之间留至少 $n/1024$ 的空隙。将上式右边的 $K(x,y)$ 改成 $K(z,y)$，对 $\sum_{\mathcal I}$ 的绝对误差由 $B_x(y,z)\le C a_s K(x,y)$、Cauchy 和 (2) 控制，至多为
$$
              C(sd/n)L^2+n^{-30}.
$$
具体地，对每个 $z-x$ 固定用 (2)，把第一点从原点平移到全周期盒只给平方和添一个体积因子，再对 $z-x$ 平均。误差式中的常数对应 (3) 和 $K(x,z)\asymp a_s$。

余下的项先固定 $z,y$，去掉对 $x$ 的时间差限制，保留 $t_y-t_z\in\mathcal J$。按小窗访问有
$$
 \begin{aligned}
    a_s^{-1}\sum_{\mathcal I}\operatorname{av}_{z\sim x}
                                     K(z,y)B_x(y,z)
      &\lesssim n^{-\delta_0}\sum_{\mathcal J} K(z,y)^{2-1/p}\\
      &\lesssim n^{-\delta_0+3/p}(1+L^2).
 \end{aligned}                                                       \tag{4}
$$
最后一步有至多 $V^2$ 个点对。由全图的度数和场强有界，$\chi\ge K(x,x)\gtrsim1$。取 $3/p<\delta_0/2$，以上得到
$$
                  \sum_{\mathcal I} B_x(y,y)
                           \lesssim n^{-\delta}\chi^2 A              \tag{5}
$$
其中 $\delta>0$ 也取到使 $sd/n\lesssim n^{-\delta}$。

## 开路端的贡献

由 $S_x=2X_xY_x$ 的实色展开，
$$
       4B_x(y,y)\le\langle S_xS_y\rangle_h
                    \le4 B_x(y,y)+4m B_x(y,h).
                                                                    \tag{6}
$$
两条 $Y$ 腿必须直配；两条 $X$ 腿互配时恰为第一项。否则两条 $X$ 腿均接场。先抽 $Y$ 路和 $x$ 的场路，余图中 $y$ 端磁化至多 $m$，见[真实配偶分类](../amplitude/source.md#把二荷窗的矩带入正场)。$B_x(y,h)$ 用 $h$ 表逐点场组成的非负权，场腿抽出后的组合因子与此读数相同。

将 (3) 用在 $B_x(y,h)$。在**所有** $x,y$ 上求和，上界为固定倍的
$$
  a_s^{-1}\sum_{x,y}\operatorname{av}_{z\sim x}
             [m B_x(y,z)+K(x,y) B_x(z,h)] .
$$
第一项先在 $x$ 上使用小窗访问，再用 $\sum_y K(z,y)^{1-1/p}\le V^{1/p}\chi^{1-1/p}$。第二项先对 $y$ 求和给 $\chi$，再用
$$
       \operatorname{av}_{x\sim z} B_x(z,h)
        \le C a_s n^{-\delta_0}h \sum_y K(z,y)^{1-1/p}
        \lesssim a_s n^{-\delta_0+3/p} m .
$$
故乘回 (6) 的 $m$ 后，两项总计 $\lesssim n^{-\delta} V m^2\chi=n^{-\delta} q\chi^2$。这里并未把每个 $y$ 的横向桥都用磁化上界替代。

由 (5)、(6)，(1) 对 $\sum_{\mathcal I}$ 已成立。对其余时间差，只对 $S$ 的**整层和**用正转移。写 $F$ 为层上 $\sum S_x$ 的乘子，$P$ 为单步正转移。未归一化整层二点
$$
         \operatorname{Tr}(F P^t F P^{n-t})
             =\sum_{a,b}|F_{ab}|^2\lambda_a^t\lambda_b^{n-t}
$$
对 $0<t\le n/2$ 不增，因交换 $a,b$ 后配对即可。每个空间位置项又都非负。将任意 $[n/4,n/2]$ 中的时间差放大至 $\mathcal I$ 内的整层平均，至多损绝对常数。另一半按时间对称。这证明了 (1) 对所有所称两段成立。

## 纪录上的必要条件

在[发散剂量](patch.md)取到 $A_n$ 的无界二进纪录时，令 $A=1+A_n$，保留该处的坏周期盒及 $q\asymp A_n$ 的场。用[原始访问与二荷 (2)](fast.md#两次插入时保留度数)及 (1)，对相隔 $n/4$ 的两段，
$$
     E\sum_{\ell\ \mathrm{全线路}}N_B(\ell)N_C(\ell)
                 \lesssim n^{-\delta} A_n\chi_h^2.
$$
据此在[同一片截出快段](light.md#由同一片截出许多快段)的证明中将门槛改成 $C\chi_h n^{-\delta/2}$，仍有固定正概率在指定宽 $n/4$ 的段中**同时**见到至少 $c A_n$ 条奇绕闭圈各不超出此门槛。原环面撤去纵场后以 $\chi_0$ 代入也成立。该结论可与[按压强的严格增益](light.md)取较好的门槛。仍须排除这样的快段。
