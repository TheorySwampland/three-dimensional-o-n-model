# 在同一物理网上支付平带的完整负项

**研究推导，待复核。** 取[物理两轨](rail.md#剖面和结论)的三维自由 XY、$\beta_\chi$、任一方差单位磁聚点 $P$ 及同一列格距 $1/N_j$ 和超滤。采用[物理矩形的精确极限](../cofinal/rectangle.md#结论)、[各方向的条带率](../comparison/tilted.md#条带率由磁聚点决定)、[矩形与整个外部的分离](../guard/square.md)、[物理 Lorentz 协变](../armmotion/boost.md)。下文给出[周期延拓的平带下界](../armmotion/period.md#条件及结论)，包括[短词递推](../selection/pulse.md#所需的运动表)使用的次序。只用一个长矩形就能得到所需定性结论。

## 同一列的率

令 $R>0$ 为物理圆盘半径，$a=2R$。取平直剖面 $i_0=(0,a)$，长度 $L$，和任意有肩部的 $w\le i_0$。写 $V_w=V_{k_w}$，$V=V_a$，$U=U_0$。$Z$ 为两端尾片的代数。目标率为
$$
                 z=Z_P(a)=\lim_{j\to\infty} N_j i(aN_j) ,
$$
右边 $i$ 为原格均角的条带缺额。等式由[所有方向的识别 (5)](../comparison/tilted.md#条带率由磁聚点决定)得出，亦为[磁矩形率 (2)](../armmotion/rate.md#极限及上界)，且 $0\le z\le C/a$。这份率和[原格有限直臂 (7)](../selection/contact.md#同一磁聚点的有限臂)中的 $E_{N_j R}(N_j u)$ 用同一列。若按半径单位读为 $(S_{\log R}P,u/R)$，相应的单位半径条带率为 $Rz$，换回物理长度仍为 $z$。

对任意 $\delta>0$ 可取 $D_*,A,L_0>0$，使所有 $L\ge L_0$ 上，
$$
     \boxed{\qquad
          k_w(x)\ge a+D_*\ \ (A\le x\le L-A)
             \quad\Longrightarrow\quad
                    N(w,i_0)\ge(z-\delta)L .
             \qquad}                                               \tag{1}
$$
常数可只依赖于 $a,\delta$。这里 $N$ 是[两次增量的和 (2)](rail.md#剖面和结论)，并未把它认成两个绝对互信息之差。从定义，对 $U$ 内任一有限保单位完全正读数 $\Phi$ 有
$$
          N(w,i_0)\ge c(V_w,V;U\vee Z)
                     \ge I(\Phi:V)-I(\Phi:V_w).                   \tag{2}
$$
正是[单边探针](../armmotion/line.md#读数)在物理空间的版本。两侧均为真实物理代数。

## 一只长矩形足够

记 $J_P(D,W,a)$ 为横向区间相同、长 $W$，纵向分别为 $(-D,0),(a,a+D)$ 的两物理矩形的有限输出互信息上确界。由[原格矩形与条带缺额 (1)](../guard/strip.md)及同一列的精确极限，$D\ge100(1+a)$ 时
$$
              |J_P(D,D^2,a)-zD^2|\le C_a D .                       \tag{3}
$$
取 $d\ge1$，令
$$
       \lambda=\frac a{a+4d},\qquad b=\frac a\lambda=a+4d,\qquad
       D_*=\frac a{\lambda^2}-a,\qquad t=\frac D\lambda .
$$
以下 $A$ 可任取固定正数。假设某个长 $W$ 的区间 $I=(x_0,x_0+W)$ 满足
$$
            I\subset [A+2b+t,\ L-A-2b-t].
$$
在 $I\times(-D,0)$ 内的任意 $\Phi$ 都满足
$$
                   I(\Phi:V_w)\le C\big(1+(W+2t)/d\big).             \tag{4}
$$

为证 (4)，用[平带推进](../armmotion/line.md#第二次分块残留只用固定长宽比) $(q,x,v)\mapsto(q/\lambda,x,\lambda v)$。按[水平投影 (1)](../armmotion/boost.md#水平投影与物理网)，$\Phi$ 可在矩形整个开因果发展中计算。推进后两根光坐标都在 $(-t,0)$ 内，绝对时间小于 $t$。于是推进后的读数在
$$
               P_0=(x_0-t,x_0+W+t)\times(-t,0)
$$
的发展内。将 $P_0$ 向四边加宽 $d$ 得 $P_0^+$。推进后的远端 $V_w$ 由 $q>b$ 且
$$
                 v>\sup_y[\lambda k_w(y)-(x-y)^2/(q-b)]
$$
的开区域生成。对 $\overline{P_0^+}$ 中任一平面点 $(u,z_0)$，
$$
           \lambda k_w(y)-z_0+(u-y)^2/(b-z_0)>0
                                   \qquad(y\in\mathbb R).
$$
事实上中央段有 $\lambda k_w(y)\ge b$，而 $z_0\le d<b$。段外有 $|u-y|\ge2b-d>b$ 及 $\lambda k_w(y)>0$，用 $z_0(b-z_0)\le b^2/4$ 即可。以 $y=((b-z_0)x+(q-b)u)/(q-z_0)$ 配方得到 $v-z_0+(x-u)^2/(q-z_0)>0$。这证明该远端与整张闭片严格类空。

对这种平面矩形与扩大矩形的开类空补，[原格矩形分离 (1)](../guard/square.md)在物理网给相同的上界。具体地，[物理外部包含](../armmotion/boost.md#水平投影与物理网)使闭片外的整个开类空补代数落在 $\mathcal R(\Pi\setminus\overline{P_0^+})$ 内。确实后者的对易代数落在闭片每份略大邻域的平面代数内，每一严格类空的紧内测试均与某个这样的代数对易。于是可直接用[物理曲边区域与整个外部的极限 (1)](../cofinal/arc.md#结论)，或在外部先用有限表强实现取互信息下界，再穷尽。$P_0$ 最长边至多 $W+2t$。由真空协变性得到 (4)，其常数与长宽比无关。

现在取 $A=1$，令 $D$ 为
$$
                  D^2+2D/\lambda+4b+2A=L
$$
的正根，$W=D^2$。先定 $d$ 再取 $L$ 足够大即可。$I$ 上对立的另一矩形发展在 $V$ 内，由 (2)–(4) 直接得
$$
    N(w,i_0)\ge zD^2-C_aD-C\big(1+(D^2+2D/\lambda)/d\big).            \tag{5}
$$
因为可在 (2) 对 $I\times(-D,0)$ 的读数取上确界，正项至少为 (3) 的对应值，负项有共同上界。不用把 $V$ 本身限制成有限维。$D^2/L\to1$ 且 $D/L\to0$，所以先取 $d$ 大使 $C/d<\delta/2$，再令 $L$ 充分大，便有 (1)。这一步固定 $D_*$ 后允许 $L$ 任意增加，无须随周期数改变退让量。

## 端部逐档减小深度

还可改进 (5) 中的端部损失。对任意 $d\ge1$，取同一 $\lambda,b,D_*$，$A>0$。在 (1) 的退让条件下有
$$
        N(w,i_0)\ge zL-C_a
           \big[A+1+L/d+(1+d)\log(2+L)\big].                      \tag{6}
$$
以下给出估计细节，不要求在 (1) 中使用这份加强。

先记一般矩形的下界。在 $W\ge 8D,\ D\ge100(1+a)$ 时，
$$
            J_P(D,W,a)\ge zW-C_a
                   [D+W/D+\log(2+WD)] .                            \tag{7}
$$
确实在[四项切分 (4)](../guard/strip.md#读外侧保护片再读贯穿切口)中，取逆格距 $N$，$G=DN/2$，段长 $(W-D)N$，保护宽 $d_0=aN/(4D)$，原间隔 $aN+2d_0$。扩大后的矩形长 $WN$，深不超过 $DN$，间隔恰好 $aN$。令重复次数趋于无穷，按[该处 (2)](../guard/strip.md#长矩形的三项熵)的下界，得到
$$
       (W-D)N\, i_\nu(aN+2d_0)
           \le J_\nu(DN,WN,aN)
                    +C_a[W/D+1+\log(2+WD)] .
$$
由凸性及 $i_\nu(aN/2)\le C/(aN)$，把左侧的间隔换成 $aN$ 只多付 $C_a W/D$。沿实现列送 $N\to\infty$ 即得 (7)。

设 $L>2A$，取 $H_j=2^{-j}(L-2A)/4$，$j\ge0$，只保留 $H_j\ge C_a' (1+d)$ 的档，常数足够大。分别在
$$
       [A+H_j,A+2H_j],\qquad
       [L-A-2H_j,L-A-H_j]
$$
内放两份横区间，每份两端各缩 $D_j=\lambda H_j/16$，实长 $W_j=H_j-2D_j$。各放深度 $D_j$ 的一对试验。$C_a'$ 可取到 $D_j\ge100(1+a)$，$H_j\ge4b$。于是 $W_j\ge8D_j$，$t_j=D_j/\lambda=H_j/16$，每份都能按 (4) 的几何推进，且这些推进后的上侧读数都落在同一只
$$
              (A+2b,L-A-2b)\times(-H_0/16,0)
$$
的发展内。对这一整组上侧合读 $\Phi$，负项仍由 (4) 的同一证明上盖为 $C(1+L/d)$。

正项对每对试验按 (7) 取有限输出。记各个上侧输出为 $\Phi_i$，相应另一端为 $\Psi_i$，以任意次序加入。由有限互信息链，
$$
 I(\Phi:V)\ge I(\Phi_{1:m}:\Psi_{1:m})
        \ge\sum_{i=1}^m
              [ I(\Phi_i:\Psi_i)-I(\Phi_i:\Phi_{<i})] .
$$
每份同侧此前读数都离本片至少 $D_j$，故最后一项按[矩形分离](../guard/square.md)至多 $C(1+W_j/D_j)$。可先按紧内矩形实现读数，再在原格一次比较整个此前联合记录。两侧只在同一水平面上做该次比较。总长度与 $L$ 的差至多 $2A+C_a(1+d)+4\sum_j D_j$，有
$$
  \sum_j D_j\le C_a L/d,\qquad
  \sum_j W_j/D_j\le C_a(1+d)\log(2+L).
$$
(7) 中对数项相加至多 $C\log^2(2+L)$，可由 $C(1+d+L/d)$ 吸收。合并 (2) 即得 (6)。没有可用档或 $L\le2A$ 时，增大常数后由 $N\ge0$ 即可。

例如取 $d=\sqrt{L/\log(2+L)}$ 时，(6) 的总损失为 $O_a(A+\sqrt{L\log(2+L)})$，此时所要求的退让量也随 $L$ 增加。这和 (1) 中先定退让量的用法应分开。
