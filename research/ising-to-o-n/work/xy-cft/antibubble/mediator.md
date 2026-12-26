# 齐次正场里的二荷中介

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。取[弱磁化半径](annulus.md) $c_*a_s\le m\le\epsilon_0a_s$，$U\asymp b_s$，$g_s=a_s^2$，$d_s=b_s/g_s$。$C_h$ 表齐次场下的磁矩，$C_0$ 为撤场值。把全部场接到共同自由点 $\star$ 后，用 $C$ 读增广图零场矩。$x$ 固定。对任意局部位置 $u,v$，
$$
         H_{uv}=C(u+v-2\star),\quad
         B(u,v)=C(2u-v-\star),\quad G_{uv}=C(u-v).
$$
在 $1\le l=1\vee|u-v|_\infty\le s$ 有 $H_{uv}\asymp U/d_l$、$B(u,v)\asymp m b_l$，由[同层裂腿](split.md)。

## 一个有限图内积

取 $P=2x,\ Q=2\star$，用[两荷中介 (1)](../pole/gram.md#有限图内积)。端向量记 $e$，对总荷二的整数表 $T$，中介向量记 $v_T$。内积统一除以 $U$，有
$$
   [e,e]=1,\quad [e,v_{2z}]=C(2x-2z),\quad
   [v_{2z},v_{2w}]=C(2z-2w)\frac{C(2x+2\star-2z-2w)}{U}.            \tag{1}
$$
对在 $x+t e_3$ 的小固定倍 $t$ 邻域中取值的 $z$，用一张固定光滑概率密度按格点取整。写
$$
     W_t=b_t^{-2}\operatorname{av}_z v_{2z},\qquad
          h_0=\int |u|^{-2D_2}\,d\pi(u)>0 ,
$$
其中 $z=x+[tu]$，$\pi$ 是上述在 $e_3$ 附近的密度。下文证明
$$
 \boxed{\qquad
   \|W_t\|\lesssim1,\qquad
   [e,W_t]\longrightarrow h_0,\qquad
   [W_l,W_t]\longrightarrow h_0^2 .
       \qquad}                                                     \tag{2}
$$
范数界取 $1\ll t\le c_0s$。中间极限取 $t\to\infty,\ t/s\to0$，末项另要求 $l\to\infty,\ l/t\to0$。内积只在固定有限多个标签上使用，有限图算完送自由穷竭，Gram 正性保持。

## 只用局部三点和裂腿

记 $F(L,N)=C(L-N)$。若 $u,v$ 距 $z$ 分别为 $l,t$，$1\le l\le t\le c_0 s$，则
$$
                       F(2z,u+v)\lesssim b_l g_t .                 \tag{3}
$$
这是[内区三点](../amplitude/external.md#当地的三点)的齐次版本。按[带场实色配对](../amplitude/source.md#把二荷窗的矩带入正场)，两枚 $z$ 都直配时撤场，用[无场一远端](../../large-charge/onefar.md)；一枚直配时保留 $B(z,u)$ 或 $B(z,v)$ 再付另一腿的磁化 $m$；均接场时至多 $U m^2$。

设 $u,v$ 在 $t$ 尺度近邻，$d=1\vee|u-v|_\infty\le c_1 t$，$y$ 离两者都与 $t$ 同阶。则
$$
   F(2y,u+v)\lesssim b_t^2/d_d,\qquad
      F(y+\star,u+v)\asymp m b_t/d_d .                            \tag{4}
$$
两上界用[留一枚外腿的裂腿证明](../pressure/holder.md#保留一根外腿的裂腿界)，亦见[不同裂距的输入](../pressure/visit.md#在小窗保留原半径的荷比)。具体在以 $y$ 为共同锚点的比较中，$F(y+j,u+v)$ 至多 $C[F(y+j,2u)+F(y+j,2v)]/d_d$。只用到普通 Wick 上界和撤场后的[两枚近腿](../pole/lattice.md)，有界 $d$ 用有界荷换位。再用[弱磁化二荷二点](../amplitude/layer.md)及 $B$ 的上界。两对位置都裂开，内间距各为 $d$、组间相距 $t$ 时照此再用一次，得到 $C b_t^2/d_d^2$ 的上界。

为证 (4) 下界，取 $y'=u+v-y$，这里按位置向量计。由 $u$ 和 $v$ 中点的中心反射及[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
     m F(y+y',u+v)
         \le F(y+\star,u+v)G_{uy'}+ F(y'+\star,u+v)G_{uy}
         \lesssim g_t F(y+\star,u+v).
$$
而 $F(y+y',u+v)\gtrsim g_t b_t/d_d$。确实撤场后，$d\to\infty,\ d/t\to0$ 时用[普通宏观两腿 (5)](../pole/mesoscopic.md#外端条件)和[真二荷三点下界](../../embedding/association/harmonic-bridge.md#结论)；$d$ 有界时用同一下界及局部换位。若 $d/t$ 有正下界，四腿分开用[普通磁词的分离下界](../pole/word.md)。这里 $y,y'$ 的距离与 $t$ 同阶，故不要求远腿倍率趋于无穷。

## 同一壳和分离两壳

$z,w$ 都在上述 $t$ 窗，$d=1\vee|z-w|_\infty$。有
$$
           C(2x+2\star-2z-2w)\lesssim U b_t^2\,d_t/d_d .           \tag{5}
$$
沿用[原格同壳中介 (4)](../pole/interval.md#同壳真中介的统一格点版)的两次交换，现给出场端所需的换算。由 (4) 的下界，可乘 $F(x+\star,z+w)$ 再除回 $m b_t/d_d$。在差向从 $\star$ 交换，只须估计
$$
       C(2x+\star-z-2w) C(2\star+x-2z-w)
$$
及对调 $z,w$ 的一项。第二因子乘 $m$ 后，按[六点交换 (2)](../pole/interval.md#四个窄团的相对误差)，至多
$$
       U F(x+\star,z+w)+H_{zw}F(2z,x+\star)
                                      \lesssim U m b_t/d_d .
$$
对第一因子取 $a=x+[t e_3/4]$。按[同壳证明 (4)](../pole/pinned.md#同壳上界)乘 $G_{aw}$，交换 $\star$ 得上界
$$
    m C(2x+a-z-2w)
       +F(2x,2w) F(\star+a,z+w)
             +F(2x,z+w)F(\star+a,2w).
$$
后两项各至多 $C m b_t^3/d_d$。对首项在第三坐标中间作反射 $\vartheta$，$N(V)=C(V-\vartheta V)$。增广图可取 $\star$ 为固定点，用[共同背景的同号反射界 (2)](../../embedding/association/harmonic-fold.md#结论)得
$$
     N(2x+a)\lesssim b_t^2 g_t,\qquad
     N(z+2w)\lesssim N(z+w)N(2w)/N(w)
                   \lesssim b_t^4/(g_t d_d^2).
$$
最后一步用 (4) 后说明的双裂腿上界。反射 Cauchy 再除回 $G_{aw}\gtrsim g_t$，得第一因子至多 $C m b_t^2 d_t/d_d$，合并即得 (5)。碰撞处先保留标号。由 (1)、(5)，
$$
        \|W_t\|^2\lesssim
          t^{-3}\sum_{d\le Ct} d^2
                 \frac{b_d^2}{b_t^2}\frac{d_t}{d_d}\lesssim1
$$
用 $D_2+2\Delta<3$。

现取 $z$ 在 $l$ 窗、$w$ 在 $t$ 窗，$l\ll t\le c_0s$。断言
$$
  \left| C(2x+2\star-2z-2w)-C(2x-2z)U\right|
                  \lesssim b_l^2 U g_t/g_l .                      \tag{6}
$$
用[四个窄团 (2)–(3)](../pole/interval.md#四个窄团的相对误差)，把该处的 $y$ 换成 $\star$。写 $D=F(x+\star,z+w)$。由普通四腿三角 $D=m G_{xz}+O(mg_t)\asymp m g_l$。四个量为
$$
 \begin{array}{ll}
 J_1=C(x+2\star-z-2w),&J_2=C(2x+\star-2z-w),\\
 J_3=C(x+2\star-2z-w),&J_4=C(2x+\star-z-2w).
 \end{array}
$$
两次交换给出
$$
 \begin{aligned}
    |D C(2x+2\star-2z-2w)-J_1J_2|&\le J_3J_4,\\
    |m J_1-U D|&\le H_{wz}B(w,x)\lesssim U m g_t,\\
    |G_{xz}J_2-C(2x-2z)D|&\le F(2x,z+w)B(z,x)\lesssim g_t m b_l^2,\\
    m J_3&\le U D+H_{wz}B(z,x)\lesssim U m b_l/d_t,\\
    G_{xw} J_4&\le C(2x-2w)D+F(2x,w+z)B(w,x)
                                         \lesssim m b_l b_t g_t .
 \end{aligned}
$$
这里 $H_{wz}\lesssim U/d_t$，$F(2x,w+z)\lesssim g_t b_l$ 由 (3)。代回并用 $d_t\lesssim d_l$ 得 (6)。

## 弱场的局部中性读数

在 $t\to\infty,\ t/s\to0$ 时，对 $z$ 在 $t$ 窗及固定表 $E$ 含 $n$ 枚正、$n$ 枚负普通腿，设全部标签中心（包括 $x,z$）互相分离至少 $ct$，直径 $\le Ct$。则
$$
  0\le\operatorname{av}_z
   \big[C_h(2x-2z+E)-C_0(2x-2z+E)\big]=o(b_t^2 g_t^n).
                                                                    \tag{7}
$$
允许 $E$ 随 $z$ 改变。常数与误差可依赖 $n,c,C$。

确实，按[带场实色配路](../amplitude/source.md#把二荷窗的矩带入正场)，所有腿都不接场的项可以逐路撤场得到上界。若一枚普通腿接场，先抽该路，余量放回全图，用[外场净荷 (1)](../pressure/net.md)，每种选择至多
$$
                C m(m/a_t) a_t^{2n-1} b_t^2 .
$$
其余只有 $x,z$ 的腿接场，两端接场数相等。各有两枚时，先抽同点两路再抽另一点两路，至多付 $U^2$，其余普通腿付 $C g_t^n$。各有一枚时分两类。另两腿如分别接到普通伙伴，先把 $x$ 的两路同抽，再把 $z$ 的同抽，放开未抽部分的连接要求，至多付 $C(m b_t)^2 g_t^{n-1}$。这是因为同一枚二荷的两枚标签必须分别接场和一个指定普通伙伴时，质量至多 $B$，在逐次缩小的振幅上也可按 Ginibre 以原值放大。

若另两腿互配，把场、$x$、$z$、场的三段接回，按[弱磁化平面 (5)](../amplitude/layer.md#一条场路穿过多个标记)，得 $C g_t^n\int T_xT_z\,d\mu_{hh,h}$；剩余普通腿在余图放开仍由原带场读数控制。将 $x,z,E$ 一同按 $t$ 盒中的平移平均，再对 $z$ 平均。在有限图上作这两次平均，穷竭以后 (7) 的磁矩仍是原值，而后一积分的平均上极限至多 $C U b_t$，用[场端路二阶矩 (1)](../pressure/visit.md#同一系数贯穿一次矩两侧)，盒边取 $t$ 的充分大固定倍。所有这些项除回 $b_t^2 g_t^n$ 都趋零，下界为 Ginibre。这证明 (7)。

在 (7) 取 $E$ 空，由[真二荷极限](../pole/harmonic.md)及 $b_t$ 的正规变化，得到 (2) 中间一式。分开两壳时由 (6)，
$$
    [W_l,W_t]
        =\operatorname{av}_{z,w}
              \frac{C(2x-2z)}{b_l^2}\frac{C(2z-2w)}{b_t^2}
                              +O(g_t/g_l) .
$$
同样由 (7)，第二因子对 $w$ 平均后趋向 $h_0$，对 $|z-x|\le C l$ 一致，用平移及有界密度。得 (2) 末式。
