# 在局部传递式的逆中保留高层衰减

**研究推导，待复核。** 取[两端口的记号](endpoint.md)和[两格间的磁层展开](corner.md)。在本页中将局部传递直接定义为矩阵，暂不加 $O(d^M)$。全用同一有限区间，长度在 $A\mathscr L$ 以内，按从细到粗排列。内列、外行每层的维数均为 $\dim E$。最后允许另加固定数目的外行。

## 假设和结论

将 $a,b$ 视作块对角矩阵，$\mathsf T$ 为第一条下副对角线，由 $(j+1,j)$ 块 $T_j$ 组成。令
$$
     \mathsf R=(1-\mathsf T)^{-1},\qquad
         \mathsf K=b\mathsf R a,\qquad
          H=\mathsf K^{-1},\qquad X=\mathsf R a H,\quad Y=H b\mathsf R .
$$
分别取上标 $p,q$。一次项在 $q$ 处，按乘积、逆的微分法则从 $\dot a,\dot b,\dot{\mathsf T}$ 代入，$\dot{\mathsf R}=\mathsf R^q\dot{\mathsf T}\mathsf R^q$。$\Delta$ 表 $p$ 减 $q$。记 $\alpha=3+5\delta$，对标量或矩阵给
$$
         \|V\|_\alpha=\max_{j\ge i} B^{\alpha(j-i)}|V_{ji}|.
$$
函数列在块内用 $L^w(q)$ 时记 $\|V\|_{w,\alpha}$。

假定 $p,q$ 两份 $\mathsf K$ 的各项及对角块的逆一致有界，并且
$$
      \|H^q\|_\alpha\le P,\qquad
  \|(b_j^q U)^{-1}\|+\|(J a_i^q)^{-1}\|\le P .                     \tag{1}
$$
这里 $U,J$ 如[低磁层投影 (1)](corner.md#同一个有限维块和高层余项)，$P$ 一律表示可变化的 $\mathscr L$ 的固定幂多项式。使用该页 (2)–(3) 及[端点 (2)](endpoint.md#量词和传递式)。则
$$
 \boxed{\begin{aligned}
     \|H^p\|_\alpha&\le P,\\
     \|\Delta H\|_\alpha+\|\dot H\|_\alpha&\le P d,\\
                \|\Delta H-\dot H\|_\alpha&\le P d^{1+\epsilon}.
 \end{aligned}}                                                      \tag{2}
$$
这里及以下允许逐次稍减 $\epsilon>0$。上述三个界也适用于 $\mathsf K^{O,F}H=b^O X$，其中 $b^O$ 是另一份满足同样外端上盖的行。对于 $r>1$ 充分接近一，$X$ 本身在 $\|\cdot\|_{r,\alpha}$ 下同样有这三个界。特别是 (2) 第一行无需从实际场另取高层收缩，只用参照的收缩。

各式中 $\alpha$ 的权在三角矩阵的乘法中准确传递，求和至多另付区间长度 $O(\mathscr L)$。所有写作 $O(d^N)$ 的项都可先保留足够大的幂然后舍去，下文说明其一致性。由有界的 $\mathsf K$ 及对角逆，写三角逆的有限级数时，长度 $l$ 上至多有 $2^l$ 项，各项至多 $C^{l+1}$。故 $H^p,H^q$ 的模在 $d$ 的固定负幂内。$\mathsf R$ 的每块是上确界收缩，一次项只用一枚 $\dot T$，其上确界算子范数至多 $2m_0d^{-1}$。$a,\dot a$ 有固定负幂模界，$b^p,b^q,\dot b$ 的上确界对偶范数至多 $P$，由[构造外端的局部函数](endpoint.md#各自走到端点)及相对精度。于是 $X^p,X^q,\dot X$、下文出现的所有这些函数的差及其固定次数运算，均有某个 $d^{-C_1}$ 的模界。权的最大值也只有 $d$ 的固定负幂。需要上游的高次幂时并不把高层误差反复乘以这个模上界，先固定区间倍数和实际传递，最后对有限种子段估计统一选取 $N$ 即可。

## 由两端读回全部低层

先给两条线性估计。设 $W=\mathsf R^q F$ 为函数列，$V=b^q W$。在 $\|F\|_\infty$ 为固定负幂以内的情况下，
$$
       \|W\|_{w,\alpha}
             \le P\big(\|F\|_{w,\alpha}+\|V\|_\alpha\big)+O(d^N)
                              \quad(1<w<\infty).                   \tag{3}
$$
事实上对每个块 $(j,i)$，将 $\sum_{l=i}^j (T^q)^{j-l} F_{li}$ 用磁层展开放成 $U u_{ji}+W'_{ji}$。由 $d_9^*>\alpha$，余项 $W'$ 满足 (3) 右边只含 $F$ 的界。由 $b_j^q Uu_{ji}=V_{ji}-b_j^q W'_{ji}$ 及 (1)，$u$ 和 $W$ 得到 (3)。这里未直接给 $S^{j-l}$ 乘以衰减权后再求和。

反向用
$$
         |Y^q_{ji} f|\le
               P B^{-\alpha(j-i)}\|f\|_w + C_N d^N\|f\|_\infty .
                                                                    \tag{4}
$$
确实在 $Y^q_{ji}=\sum_{l=i}^j H^q_{jl} b_l^q (T^q)^{l-i}$ 中作同一展开成 $y_{ji} J+Y'_{ji}$，由 (1) 的第一项及高层余量，$Y'$ 有 (4) 的上盖。又 $Y^q a^q=1$，所以
$$
              y_{ji} J a_i^q=\mathbf1_{\{i=j\}}\,1-Y'_{ji} a_i^q .
$$
$a_i^q$ 在各固定矩中至多 $P$，模至多固定负幂，(1) 及 $J$ 的范数上盖给 (4)。这两条估计只调用参照的同一组低层读数。

## 吸收实际侧的高层

由 $b^p X^p=1$、$\mathsf R^p=\mathsf R^q+\mathsf R^q\Delta\mathsf T\mathsf R^p$，
$$
    X^p=\mathsf R^q(a^p H^p+\Delta\mathsf T X^p),
                           \qquad b^q X^p=1-\Delta b X^p .
$$
代入 (3)，用[传播的第一式](corner.md#实际步和一次项)及端点的同阶 $d^\theta$ 小量，可吸收 $P d^\theta\|X^p\|_{w,\alpha}$，得
$$
              \|X^p\|_{w,\alpha}\le P(1+\|H^p\|_\alpha).            \tag{5}
$$
同理 $\|X^q\|_{w,\alpha}\le P$。下面的等式将两份差只放在一个位置，
$$
 \boxed{\quad
   \Delta H=-H^q\Delta b X^p
                   -Y^q\Delta a H^p
                   -Y^q\Delta\mathsf T X^p .
          \quad}                                                     \tag{6}
$$
确实 $\Delta H=-H^q\Delta\mathsf K H^p$，先换外端，再用 $\Delta\mathsf R=\mathsf R^q\Delta\mathsf T\mathsf R^p$，即得。每项用 (1)、(4) 与同阶的小量，给
$$
        \|\Delta H\|_\alpha\le
                 P d^\theta(1+\|H^p\|_\alpha)+O(d^N)
$$
其中已代 (5)。吸收，得到 $\|H^p\|_\alpha\le P$ 和 $\|\Delta H\|_\alpha\le P d^\theta$。于是 (5) 在所有预定高矩中均给 $P$。再对
$$
    \Delta X=\mathsf R^q
        (\Delta a H^p+a^q\Delta H+\Delta\mathsf T X^p),
                           \qquad b^q\Delta X=-\Delta b X^p
$$
用 (3)，得 $\|\Delta X\|_{w,\alpha}\le P d^\theta$。

## 取回一次项

对 $X^p_{ji}$ 用上一步给出的高矩，先乘 $B^{\alpha(j-i)}$，使每块的各固定高阶均至多 $P$。其模仍在固定负幂内。因此传播和端点的超一次估计可对这些**已经加权**的块用，输出改取稍小的 $r>1$。端点中的 $\Delta a$ 和传播中的 $(\Delta\mathsf T)X^p$ 在 $r$ 阶、$\Delta b X^p$ 在标量范数中均有相应的 $Pd$ 上盖。将这些代入 (6) 及 (3) 即得 $\Delta H,\Delta X$ 的 $Pd$ 界。对一次项，同一等式将所有差换成点、所有上标 $p$ 换成 $q$ 即成立，故也有 $Pd$ 界。

例如
$$
    \Delta\mathsf T X^p-\dot{\mathsf T}X^q
       =(\Delta\mathsf T-\dot{\mathsf T})X^p+\dot{\mathsf T}\Delta X .
$$
首项在加权的 $r$ 阶为 $P d^{1+\epsilon}$，次项用 $\dot T$ 从 $2r$ 到 $r$ 的 $Pd$ 界和 $\Delta X$ 在 $2r$ 阶的 $P d^\theta$ 界。$\Delta b X^p-\dot b X^q$ 同理，$\Delta a H^p-\dot a H^q$ 直接用端点界及 $\Delta H$ 的界。故由 (6) 得 (2) 的末行。再用
$$
 \begin{aligned}
     \Delta X-\dot X
          &=\mathsf R^q\big(\Delta a H^p-\dot a H^q
                       +a^q(\Delta H-\dot H)
                       +\Delta\mathsf T X^p-\dot{\mathsf T} X^q\big),\\
       b^q(\Delta X-\dot X)&=-\Delta b X^p+\dot b X^q
 \end{aligned}
$$
和 (3) 得 $X$ 的末行。其它外行 $b^O X$ 先换 $b^O$ 再换 $X$，所需上盖完全相同。这就证明了结论。全部证明仅用 $q$ 的低磁层和端点、传播的局部差分，没有把两份未消元的远端配对之差直接乘 $B^{3(j-i)}$。


## 再换一端

给另一个满足相同内列上盖的 $a^I$，置
$$
    L=H\mathsf K^{G,I}=H b\mathsf R a^I,\qquad
      W=\mathsf R(a^I-a L),\qquad bW=0.
$$
则 $L$ 和 $b^O W$ 仍有 (2) 的三个界。$W$ 在 $\|\cdot\|_{r,\alpha}$ 亦有这三个界。这里每个加标的端点都可以是单独一项，额外端点不要求有低带张满性。

确实，
$$
 \begin{aligned}
   W^p&=\mathsf R^q
              (a^{I,p}+\Delta\mathsf T W^p-a^p L^p),
                              & b^q W^p&=-\Delta b W^p,\\
   L^p&=Y^q(a^{I,p}+\Delta\mathsf T W^p-\Delta a L^p)
                                  +H^q\Delta b W^p .
 \end{aligned}                                                       \tag{7}
$$
第二行来自第一行先左乘 $b^q$ 再左乘 $H^q$。先对第一行用 (3) 并吸收 $P d^\theta\|W^p\|_{w,\alpha}$，得 $\|W^p\|_{w,\alpha}\le P(1+\|L^p\|_\alpha)$。第二行用 (4) 又可吸收 $P d^\theta(1+\|L^p\|_\alpha)$，给两份零阶上盖。在 $q$ 端同样或直接令差为零。故 (7) 第二行减去 $L^q=Y^q a^{I,q}$ 后的每项都带一枚差，分别有 $Pd^\theta$ 上盖，选低矩时均有 $Pd$ 上盖。对应的 $\Delta W$ 用
$$
 \begin{aligned}
     \Delta W&=\mathsf R^q(\Delta a^I+\Delta\mathsf T W^p
                               -\Delta a L^p-a^q\Delta L),\\
                    b^q\Delta W&=-\Delta b W^p .
 \end{aligned}
$$
适用 (3)，故在高矩中得到 $P d^\theta$、在 $r$ 阶中得到 $Pd$。令差换成点，上标 $p$ 换成 $q$，得点项及 $Pd$ 上盖。最后按上一节同样的加权块展开，(7) 第二行减去零次和一次后，$\Delta\mathsf T W^p-\dot{\mathsf T}W^q$、$\Delta a L^p-\dot a L^q$、$\Delta b W^p-\dot b W^q$ 都在各自需要的范数中有 $P d^{1+\epsilon}$ 上盖。于是 $\Delta L-\dot L$，再由 (3) 得 $\Delta W-\dot W$，最后 $b^O W$ 都有同样余量。所用的模上界仍由固定次三角乘积取得。
