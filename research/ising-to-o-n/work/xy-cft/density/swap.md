# 只交换腰部内截面的两个副本

**原格推导，待复核。** 三维最近邻临界自由 XY，沿用[短负盖 (1)–(3)](lid.md)。这是一项异常的必要条件。由一份单侧稀有事件导出两副本上的交换检验，要求固定的两个读数。估计不依赖 W。用[正壁内外的独立热步 (3)–(7)](../pulserow/double.md#墙的长度)、[任意铁磁端数据 (5)–(6)](../twoleg/rectangle.md#一段正侧壁与任意端部外挂)及[有限正盖](../twoleg/aperture.md)。末节列出交换路径仍需证明的步骤。

## 结论

取[原来的两图异常](lid.md#同一份近端读数)，保持 $R,D$ 不变。以 $x=1$ 的腰部作时间零面，正壁 $W$ 在腰部两侧各长 $s=4n$ 步。只留 $W$，移去负盖及切口，不作 $I$。在腰部，用 $Y$ 记内截面，用 $U$ 记壁外角。可在有限横框中取无限长自由柱，最后使横框充分大。沿用[内外筒振幅](../pulserow/double.md#两侧各自保留两个时间参数)的 $B(y,u)$，它是这一腰部联合律对乘积 Haar 概率的非负平方根。$B_D$ 是在正侧半柱施 $D$ 的振幅，令 $\langle B_D,B\rangle=1$。两者也用作从外截面到内截面的实 Hilbert–Schmidt 算子。写
$$
                  R_0=BB^*,\qquad R_D=B_D B^* .
$$
有 $Y$ 上的两枚乘子 $0\le F,G\le1$ 使
$$
 \boxed{\quad
       \|\sqrt F R_0\sqrt G\|_{\rm HS}\longrightarrow0,\qquad
              \liminf\|\sqrt F R_D\sqrt G\|_{\rm HS}>0 .
        \quad}                                                       \tag{1}
$$
$F$ 正是[短负盖的单面测试](lid.md#只留下一个内筒截面)。$G$ 可显式取为一根等长正壁柱的全正端和自由端在另一端输出密度的比值乘归一常数，见 (7)。两枚都不读外截面。$B_D$ 的范数仍一致有界。

式 (1) 的两项平方均是非负的非对角矩阵元。具体地，取两份同样的腰部，写 $S_Y$ 为只交换两份 $Y$ 而保留各自 $U$ 的酉。对四枚非负半柱振幅有
$$
 \begin{aligned}
    Q(B_1,B_2,B_3,B_4)
       &=\left\langle B_2\otimes B_4,\,
               S_Y(F\otimes G)(B_1\otimes B_3)\right\rangle\\
       &=\operatorname{Tr}\big(F B_1 B_2^* G B_3 B_4^*\big).
 \end{aligned}                                                       \tag{2}
$$
$F\otimes G$ 的两个乘子分别作用在两份内截面。第二行只须对两个外角分别积分。于是
$$
 \begin{aligned}
   Q(B_1,B_2,B,B)&\to0,\qquad Q(B,B,B_3,B_4)\to0,\\
                        \liminf Q(B_D,B,B,B_D)&>0 .
 \end{aligned}                                                       \tag{3}
$$
第一行只要求两枚可变的振幅二阶有统一上界。此时对第一种排列用两枚 Hilbert–Schmidt 算子的 Cauchy，
$$
   Q(B_1,B_2,B,B)
       \le\|\sqrt F B_1 B_2^*\sqrt G\|_{\rm HS}
                                     \|\sqrt G R_0\sqrt F\|_{\rm HS}
       \le \|B_1\|_2\|B_2\|_2\|\sqrt F R_0\sqrt G\|_{\rm HS} .
$$
第二种排列同理。因此只改变同一副本时趋零，跨副本各作一份改变却能有正下界。

## 两个截面的传递

内外截面的首值一转移分别写成 $T,S$，均为正自伴保正收缩，$T$ 的正单位首向量记为 $\Omega$。先在任一足够大的有限横框中计算，$T$ 不依赖该框。记 $\Psi$ 为正壁尽头接回完整半柱的端数据，取总因子使
$$
                    B=T^s\Psi S^s,\qquad \|B\|_2=1 .
$$
如上既把它当矩阵，又把两端读数当一枚向量。本页的 $\|B\|_2$ 就是后者的二阶范数。记 $\Psi_D$ 为把它的未分离半柱施加 $D$ 后的矩阵，取上文对 $B_D$ 的归一。$D$ 的全部端点严格在两筒重新相通之后。由[两侧各自的长度界 (5)](../pulserow/double.md#两侧各自保留两个时间参数)，对 $j,k$ 与 $n$ 同阶，
$$
           \|T^j\Psi S^k\|_2+\|T^j\Psi_D S^k\|_2\le C .
                                                                    \tag{4}
$$
这里 $R$ 任意固定，正长度常数可依赖它。若先在无壁全筒归一 $D$，再改到本页归一，因 $D$ 离正壁有正物理间隙，只差有双向界的倍数。

写 $m=n-\lfloor n/2\rfloor$，$e$ 是内截面全正角的单位点质量。令
$$
        a_j=T^j1/\|T^j1\|_2,\quad a=a_m,\qquad
        g_j=T^je/\langle\Omega,e\rangle,\qquad
                            c_j=S^s\Psi^*g_j .
$$
对一切与 $n$ 同阶的 $j$，$\|g_j\|_2$ 有界，$\langle\Omega,a_j\rangle$ 有严格正下界，见[直柱端图比较](../twoleg/rectangle.md#一段正侧壁与任意端部外挂)，或直接用[自由端与首向量 (3)](../mask/pillar.md#在正侧壁下取热对角)。对 $g_j$ 提出一半步数给 $\Psi$，(4) 即给 $\|c_j\|_2\le C$。

内截面给定 $Y$ 后，若把从腰部到左侧切口的内筒用自由端收住，就产生向量 $a$。在外筒，左侧从壁尽头 $x=-3$ 到负盖 $x=-2$ 仍有内筒的一段，起点同外筒相连，终点钉正。这一段恰长 $s-3n=n$ 步。负盖至切口间的其余内筒已被切出，未进入外侧权。故[短负盖 (3)](lid.md#只留下一个内筒截面)两份均值恰为
$$
         \frac{\langle F a,B c_n\rangle}{\langle a,B c_n\rangle},
           \qquad
         \frac{\langle F a,B_D c_n\rangle}{\langle a,B_D c_n\rangle}.
                                                                    \tag{5}
$$
两式的帽端和壁端固定自旋带来的常数各自约消。这里保留了外筒再接入的 $\Psi$，未把两筒在壁外当作独立图。

## 选择同一份外端权

对 (5) 的分母给出统一的正下界。置 $K=\Psi S^{2s}\Psi^*$，它的两端为原壁尽头的两个内截面。它是非负场的铁磁端图，两个端点表允许通过外筒相连。$1=\operatorname{Tr}(T^{2s}K)$。而
$$
                 T^{2s}(y,y')\le C_R a_s(y)a_s(y')
$$
由核的 Cauchy 及[热对角 (2)](../mask/pillar.md#在正侧壁下取热对角)得到。故 $\langle a_s,K a_s\rangle\ge c_R$。在这个配对内，每一端均可单独换成 $g_j$ 或 $T^s a$，只需 $j$ 和 $n$ 同阶，比例有双向常数界。确实固定另一端后，把 $K$ 连同已固定的端图并为一份非负场铁磁外挂，再在当前端应用[直柱的比较 (5)](../twoleg/rectangle.md#一段正侧壁与任意端部外挂)，以其同 $\Omega$ 的配对为公共量。当前端换前换后同 $\Omega$ 的内积均有上下常数界。故
$$
                  \langle a,B c_n\rangle
                     =\langle T^s a,K g_n\rangle\ge c_R .
$$
$B_D$ 的情形是对上述合图另施 $D$ 后除以原归一因子。在 $j=n$ 时，合图就是 (5) 所述切口、壁和负盖的实际几何。故该分母与前一分母之比由[分离改动 (2)](../twoleg/pillar.md#分离改动的费用)在有无这些紧改动时比较 $D$ 得到双向常数界。两分母上界也可由 (4) 得到。

现在只改变 $c_j$ 的 $j$。两分子均为非负二阶向量经 $T^{j-j_0}$ 后的配对，其中 $j_0=\lfloor n/4\rfloor$，一端是 $g_{j_0}$，另一端为
$$
                   T^{j_0}\Psi S^s B_i^* F a,\qquad i=0,D ,
$$
这里 $B_0=B$。两端二阶上界由 (4) 给出。由[正时间比值分区的传递](lid.md#负端热步)，从 $j=n$ 改到 $j=s+m$，第一分子仍趋零，第二分子仍有严格正下界。对于后者若有趋零子列就反向传回 $j=n$。这一步允许长度不再对应同一物理子图，未比较两份实测密度。由于 $c_{s+m}=B^*g_m$，得
$$
          \langle F a,R_0 g_m\rangle\to0,\qquad
                   \liminf\langle F a,R_D g_m\rangle>0 .          \tag{6}
$$

## 两枚有界乘子

对 $j=m$ 的正壁柱，给定另一端 $y$ 时全正端的密度由另一端也全正时的密度上盖。因此
$$
        \frac{T^m e(y)}{T^m1(y)}
                    \le\frac{\langle e,T^m e\rangle}
                              {\langle e,T^m1\rangle}
                    \le C_R\frac{\langle e,\Omega\rangle}
                                   {\langle1,\Omega\rangle}.
$$
第一步是[指定角的 Fourier 比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)用 Fejér 核取密度，另一端只给半层横边和正场，均为非负强度。第二步用同一[直柱的端图比较](../twoleg/rectangle.md#一段正侧壁与任意端部外挂)。又 $\|T^m1\|_2\le C_R\langle1,\Omega\rangle$。故可取
$$
                       G(y)=\frac{g_m(y)}{C_R' a(y)}\le1           \tag{7}
$$
其中 $C_R'$ 充分大且与格距无关。

在仅钉 $W$ 的原图中，把内筒从腰部向两边各留 $m$ 步，再行截断，两个端层给半权。新腰部内角密度是 $a^2$，其它角已在独立分支。补回时只有两份离腰部有正隙的增边和加场，故[分离改动后的上盖](../twoleg/pillar.md#分离改动的费用)给
$$
                 R_0(y,y)\le C_R a(y)^2,\qquad
                          R_0(y,y')\le C_R a(y)a(y').
$$
第二步再用一次核的 Cauchy。于是
$$
 \begin{aligned}
      \|\sqrt F R_0\sqrt G\|_{\rm HS}^2
               &\le C_R\langle F a,R_0 G a\rangle,\\
      \langle F a,R_D G a\rangle
               &\le\|\sqrt F R_D\sqrt G\|_{\rm HS}.
 \end{aligned}
$$
后一式因为 $\|\sqrt F a\|,\|\sqrt G a\|\le1$。连同 (6)–(7) 证得 (1)。

各步可先在横框充分大时使用 (5)，两测试的误差在每个固定格距可取小于 $1/n$。事实上只涉及有限组紧改动下的有限内角表，有限横框转移先取长时间极限，再用全格自由耗尽，见[有限横截面到全格](../pulserow/double.md#投影内筒)。以上上下界对足够大的横框统一。式 (1) 的 Hilbert–Schmidt 范数只在有限内截面上取，(3) 可直接使用所选的有限横框列。

## 还须传递哪一项

按[单远盒检验 (3)–(5)](../twoleg/space.md#直接用一只远盒)，如能排除 (1)，即可推出磁空间等于物理真空生成空间。式 (3) 说明只需把一枚插入从一张副本移到另一张。两个副本在外角上按原标号相接，在内角上交叉相接。两处都出现了 $F,G$ 的测量。$S_Y$ 有负谱，这一写法本身未给出跨缝的反射正性。即使两枚乘子都在同一腰部，仍未证明可让移动的删弱穿过所读内截面。这里也没有把两个不同副本在同一位置的改动视作同一条位置参数上的解析延拓。
