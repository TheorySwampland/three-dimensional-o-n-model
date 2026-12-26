# 一条普通桥外的空盒与两侧二点比较

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。记 $x$ 为普通盒和的上指数，$p=\limsup_R\log_R(R^3 b_R)$ 是二荷时间上指数。以下只假设
$$
                      x=2,\qquad p<2 .
$$
从[相对能量 (3)](energy.md#选择同时受控的尺度)取同一列尺度，$g_R=R^{-1-o(1)}$，$m_R=R^3 b_R$。固定非零非负光滑紧支磁窗，放到尺度 $R$ 并以初图方差单位归一为 $F$。在固定 $R$ 的充分大有限偶周期图抽一条 $F\to F$ 普通桥，概率记 $\mathbb P$，实际占时为 $T$，$q=\mathbf1-T$。初图、末图的真实二点核记 $G,G_q$，两者都用 $z=s^1+\mathrm i s^2$ 的单位，末图自旋含实际半径。桥走过的全部格点记 $P$。以下概率下界均取热力学下极限。

## 结论

设
$$
      0<\nu<\frac{(2-p)(3-p)}4 ,
      \qquad
      C_q(y)=\sum_j G(y,j)\,T_j\,\frac{G_q(j,F)}{q_j}.
$$
则有固定 $c>0,C<\infty$ 和一座固定比例的内盒 $J\subset\{F>0\}$，使以至少 $c$ 的概率，$P\subset Q_{CR}$，且可以取中心 $y\in J$，有
$$
  \boxed{\begin{aligned}
     &Q_{R^\nu}(y)\cap P=\varnothing, \qquad
       G(u,F)\asymp\sqrt{g_R}\quad(u\in Q_{R^\nu}(y)),\\
     &\frac1{|Q_{R^\nu}|}\sum_{u\in Q_{R^\nu}(y)}
                           G_q(u,F)=o(\sqrt{g_R}),\\
     &\sup_{u\in Q_{R^\nu/2}(y)} C_q(u)
                   \ \le C\,\sqrt{g_R}\,R^3 b_R^2 .
  \end{aligned}}                                                    \tag{1}
$$
这里的小量上界可取为沿此列趋零的确定数乘 $\sqrt{g_R}$。因此若 $p<3/2$，即使只在这样的未改动盒内按平均值比较初、末图，单侧估计
$$
              G(u,F)-G_q(u,F)\le K C_q(u)                         \tag{2}
$$
所需的 $K$ 也至少为 $c/(R^3 b_R^2)\ge R^{3-2p-o(1)}$。这里是关于假设 $x=2,p<3/2$ 的必要条件。对一张固定平面的 XY 图，[两图比较 (2)](duhamel.md#一张确定的平方半径表减去时间)正有这种估计。对一般球面图还缺少初、末振幅之间的平均比较。尤其 (1) 本身不证明两项假设矛盾。

另有同一条桥上的非负窗
$$
               Y_i=\frac{\mathbf1_I(i)T_i}{m_R\sqrt{g_R}},
$$
其中 $I$ 是 $J$ 内留出固定比例余地的小盒。若 $p\le3/2$，则
$$
            \mathbb E G_q(Y,Y)
             \lesssim_\epsilon \frac{R^\epsilon}{m_R g_R}=o(1)
                      \qquad(0<\epsilon<3/11).                    \tag{3}
$$
相反，初图上 $G(Y,Y)$ 以固定正概率有正下界。可将该事件与 (1) 同时取得。这里允许在看到桥后选取 $Y$。

## 平移同一枚占时标记

取
$$
       \frac{2\nu}{3-p}<\lambda<\frac{2-p}{2},
                 \qquad L=\lfloor R^\lambda\rfloor,\quad
                       h=\lceil R^\nu\rceil .
$$
可设 $\nu<\lambda$，因为 $p\ge1$。由[内盒估计 (5)–(6)](response.md#取内盒)，有固定正概率使 $\sum_I T_i\ge c_1 m_R$。由[六面出盒](../twoplane/cut.md#总代价)可将桥限制在 $Q_{CR}$，只损任意小的概率，具体是固定两根窗腿后逐面反射，单面付 $C' g_R/C$ 再乘窗总权的平方。还可以要求
$$
          \mu=\sum_{i\in I} \frac{T_i}{m_R}\delta_i,\qquad
          \mu(Q_l(z))\le C_1(l/R)^s
                 \quad(1\le l\le R),\qquad s>1+\eta ,              \tag{4}
$$
其中 $\eta$ 如[初图两列上界 (3)](energy.md#选择同时受控的尺度)，$\mu$ 总质量有常数界。确实用[同文 (6)](energy.md#原子的响应损失会在附近的平均上消失)的并集估计即可，常数 $C_1$ 取大。到此留下的概率仍有固定正下界。

选 $i$ 按 $\mu/\mu(I)$，再独立按 $Q_L$ 上均匀分布选 $v$，取 $y=i+v$。对满足上述事件的路径，此选法的联合质量可始终以 $\mu/c_1$ 上控。由[标记附近的估计 (7)](response.md#将记录位置在附近均匀展开)，$|u-i|_\infty\le 2L$ 时
$$
            \mathbb E T_i G_q(u,F)
                  \lesssim L^2(b_R/g_R)\sqrt{g_R}\,\mathbb E T_i .
$$
右边的 $L^2 b_R/g_R$ 趋零。将 $u=y+w$ 对 $w\in Q_h$ 平均，再对 $v,i$ 按所述办法合计，Markov 不等式给 (1) 的第二项。内盒初图下界及上界由 $h+L=o(R)$ 和[同一处 (5)](response.md#取内盒)得到。

### 留出没有改动的空盒

由[小盒内的真实时间及步数](../replica/recordtime.md#任意一层的局部时间)，除去趋零的概率，每个 $Q_{4L}(i)$ 内的总访问次数不超过 $R^\epsilon L^p$，$\epsilon>0$ 可任取。这里从时间换成步数时可使用给定步列后的独立指数数值，把盒内保留的访问按原次序另排一次。条件于步列及配对，若有至少 $C\log R$ 枚，则这些指数和至少为其数目的一半，例外为任意预定负幂。与所引文的分母一致上界一起对多项式个格盒求并即得，毋需访问都在一个连续时段。

在 $P\cap Q_{2L}(i)$ 取极大 $4h$ 分离集。若其点数大于一，每个所选点到另一点之间的路径在前者的 $h$ 邻域内至少花 $h$ 步，这些邻域不交。因此点数至多 $1+R^\epsilon L^p/h$。$y$ 在 $Q_L(i)$ 中落入 $P$ 的 $h$ 邻域的条件概率至多
$$
          C[(h/L)^3+R^\epsilon h^2 L^{p-3}]=o(1)
$$
对足够小的 $\epsilon$ 成立。这证明 (1) 的空盒要求，可以将空盒半径换成 $4h$。

## 核乘积的上界

所有 $j\in Q_{CR}$ 有
$$
       \mathbb E\,T_j G_q(j,F)/q_j\lesssim b_R^2/\sqrt{g_R}.        \tag{5}
$$
不带 $1/q_j$ 时，用[三荷的同号源比较 (3)](response.md#一次标记的严格损失)。可先扩大原窗到覆盖 $Q_{CR}$ 的均匀窗 $W\ge F$，高度 $C'/(R^3\sqrt{g_R})$，使 $G(j,W)\asymp\sqrt{g_R}$ 且 $\langle z_j^2\bar z_W^2\rangle\lesssim b_R$，见[盒内一访上界](../twoplane/average.md#结论)。这一步在三根腿各自线性展开后作上界，无需维持新窗的方差为一。

对于 $1/q_j$，在 $j$ 处切开旧桥后，续接一根 $j\to F$ 桥。三条指定桥可以各用一种实色。给定边数及配对后，在 $j$ 的 $d$ 个接合中，前两条用了 $n$ 个，因第三条仍有根接合而 $n\le d-1$。未用的平方半径 $q_j$ 的条件律为 $\operatorname{Beta}(N/2+d-n,n)$，由[同点的单纯形份额](../../large-charge/heisenbergmark.md#球面配对与份额)即得。逆一次矩至多 $C(1+d)$，三色实配对下局部重数有一致一阶矩，见[真时间与条件均时](../steep/coordinate.md#真时间与条件均时)中的奇偶展开。这给 (5)。

在 (4) 下，将 $\mu$ 按 $Q_L$ 作平移平均得到 $\mu_L$，仍有 (4)。初图满足 $G(u,j)\lesssim g_R(R/l)^{1+\eta}$ 于 $l=1\vee|u-j|_\infty\le R$，更远有 $O(g_R)$，都只在所取固定倍数盒内使用。可用[最大坐标上的反射](../onset/radial.md#最大坐标上的反射)和该列尺度比较，充分大有限图逐点逼近。对所有 $|w|_\infty\le h/2$，当 $|y-j|_\infty\ge 2h$ 时，$G(y+w,j)$ 同时受上述距离核的固定倍数控制。故由 $s>1+\eta$ 合计二进壳，在 (4) 的每份样本上有
$$
      \sum_{y:\ |y-j|_\infty\ge2h}
                 \mu_L(y)\sup_{w\in Q_{h/2}} G(y+w,j)
                        \lesssim g_R .
$$
把 (1) 的空盒半径先取为 $4h$，再放宽为对所求和的每个 $j$ 单独保留这一距离限制。于是期望意义下，$C_q$ 的所需上确界至多
$$
           C g_R\sum_{j\in Q_{CR}}\mathbb E\,T_j G_q(j,F)/q_j
                        \lesssim \sqrt{g_R}\, R^3 b_R^2 .
$$
这里用的是上述事件及所选中心的未归一积分。取充分大常数作 Markov 截断，即得 (1) 的末项。

## 直接读两根占时腿

若 $i\ne j$，把两枚标记先后切开，再加一根 $i\to j$ 普通桥。[两处的指定配对 (1)](../returnpath/triangle.md)取 $n=2,c=2$ 给
$$
         \mathbb E T_i T_j G_q(i,j)
                     \lesssim_\epsilon R^\epsilon b_R B_D^2,
                    \qquad D=|i-j|_\infty,\qquad i,j\in I.
$$
同点直接用 $T_i^2\le T_i$。若 $p\le3/2$，则 $\sum_{D\le CR}D^3 B_D^2\lesssim_\epsilon R^\epsilon$，按二进数求和。合计除以 $m_R^2 g_R$ 即得 (3)，末步用了[逐尺度下界 (1)](count.md#逐尺度下界)，$m_R g_R\ge R^{3/11-o(1)}$。在 (4) 且 $\mu(I)\ge c_1$ 时 $G(Y,F)\gtrsim1$，故初图则有 $G(Y,Y)\gtrsim1$。与[带号窗的放大](energy.md#一张确定窗与一条普通桥)一起看，即便只在同一座小盒里，末图与初图之间的二次型比较也要区分检验窗的符号及取样位置。
