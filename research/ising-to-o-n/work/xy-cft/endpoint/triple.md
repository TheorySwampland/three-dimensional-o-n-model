# 真二荷加一条同号腿的同壳中介

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$，假设非零磁场全格距收敛。在[真二荷分离核](../pole/harmonic.md)中写
$$
        q=2\Delta,\quad D_2=q+\alpha\le3/2,\quad
        d=D_2+\Delta,\quad D_3=d+\alpha=2D_2-\Delta .
$$
$D_3$ 暂只表示估计中出现的次数，不假设格点三荷有该指数。$2x$ 表 $Y(x)$，单个位置表 $Z$。下文所有交换都先在原格上做，按出现的真二荷与普通腿分别定标。原格重合标签仍保留编号。

取 $x=0,y=Re_1$，
$$
        P=2x+i,\quad Q=2y+j,\quad
        T=2z+a,\quad U=2w+b .
$$
设 $p=|i-x|\ll s,\ h=|j-y|\ll R,\ s\ll R$。$z,w$ 在 $s e_3$ 的小固定倍 $s$ 邻域，$a,b$ 在 $2s e_3$ 的小固定倍 $s$ 邻域，记 $\ell=|z-w|>0$。下式常数不依赖 $\ell/s$ 或 $|a-b|/s$。
$$
 \boxed{\qquad
    C(P+Q-T-U)\ \lesssim\
     (ph)^\alpha R^{-2D_3}s^{-2d}(\ell/s)^\alpha .
     \qquad}                                                       \tag{1}
$$
特别当 $D_2=3/2$，最后一份距离幂足够使[定向数内积](../pole/gram.md#有限图内积)的同壳核可积。

## 三枚同号标签

简记 $g=g_s=s^{-q}, B_s=s^{-D_2}, B=B_R, G=g_R,\ d_s=s^{-\alpha}$。任一组三枚正腿 $A$ 在同一镜面的一侧，距离镜面均与 $L$ 同阶，直径 $O(L)$。选最近的一对，宽度 $r$，三腿直径 $t$。置
$$
                m(A)=r^\alpha t^\alpha .
$$
若最近的一对是真二荷，把 $r^\alpha$ 换成一。则反射范数满足
$$
             \|A\|_{\rm refl}\lesssim
                   m(A) B_L^2/\sqrt{g_L}.                           \tag{2}
$$
取最近对为 $u+v$，另一腿 $c$，镜像用撇。由[六点交换 (2)](../pole/interval.md#四个窄团的相对误差)，
$$
 G(u,u') C(A-A')\le
    C(u+v-u'-v')C(u+c-u'-c')
        + C(u+v-u'-c')C(u'+v'-u-c).
$$
对四个四点分别用[独立两宽度上界](../pole/history.md#结论)及正规变化即证。若某宽度与 $L$ 同阶，该端也可直接用单端界或 Wick。故两个能如此分离的三元组的费用至多 $C L^{-2D_3}$ 乘两份 $m$。

下文 $k$ 是 $z,w,a,b$ 中某个编号，写 $N_k=z+w+k$，与 $z$ 或 $w$ 同址时用真二荷，写
$$
       e_k=\begin{cases}1,&k=z,w,\\ s^\alpha,&k=a,b.\end{cases}
       \qquad m(N_k)\asymp \ell^\alpha e_k .
$$

## 只放一枚远端

先证
$$
       C(2x+y-N_k)\lesssim
                         G B_s^2 d_s\,\ell^\alpha e_k .                \tag{3}
$$
令 $H(u,v)=C(z+w-u-v)$，$F(u,v)=C(N_k-u-v-y)$。如[有限远端的望远镜 (4)](../virial/third.md#有限远端的望远镜)，
$$
 \begin{aligned}
 F(u,v)H(u',v')
   \le{}&H(u,v)F(u',v')\\
        &+C(N_k-u-v-u')H(y,v')
          +C(N_k-u-v-v')H(y,u').
 \end{aligned}                                                     \tag{4}
$$
事实上差向为 $k+u'+v'-u-v-y$，倒读到 $y$ 的迹。取 $u=v=x$ 时 $F(u,v)$ 与 $H(u,v)$ 同时保留真二荷。

取射线 $b_0=e_1-e_3$，在 $s\le L\le R/8$ 的二倍递增序列取 $(u,v)=(L b_0,2L b_0)$，$(u',v')$ 为下一对。由[同号点裂](../pole/strong.md#结论)和[分离三点的严格正性](../pole/anchor.md#同一团的两个反号窄对)，
$$
  H(u,v)\asymp B_Lg_L\ell^\alpha,\qquad
  H(y,v'),H(y,u')\lesssim G B_L\ell^\alpha .
$$
上界是[单端的原格比较](../pole/history.md#结论)。下界用 $\ell/L$ 足够小，缩放后正腿点裂的负端始终在分离紧集上。两项三荷费用各至多 $C B_L^2 g_L\ell^\alpha e_k$，由 (2) 过第三坐标面反射。于是不等式除以两份 $H$ 后，递推的增量是 $O(G d_L e_k)$。末端 $L\asymp R$ 时用第一坐标镜面把 $N_k$ 与 $u,v,y$ 分开，仍用 (2)，比值至多 $C G d_L e_k$。

在首步取 $u=v=x$，另一对取 $s b_0,2s b_0$。这时
$$
  H(x,x)\asymp B_s^2\ell^\alpha,\qquad
  C(N_k-2x-u'),C(N_k-2x-v')
                      \lesssim B_s^4 s^\alpha \ell^\alpha e_k/g_s .
$$
第一式亦可由强同号点裂配对 $Y(x)$ 得到，第二式直接用 (2)。故首步比值的增量仍至多 $C G d_s e_k$。因 $\sum_L d_L\lesssim d_s$，乘回 $H(x,x)$ 得 (3)。

对另一方向有
$$
       C(2y+x-N_k)\lesssim
                        B^2 B_s \ell^\alpha e_k .                    \tag{5}
$$
当 $k$ 不与 $z,w$ 重合时，在 $C(2y-z-w)$ 上加 $x-k$，由[窄对及额外普通腿 (1)](../pole/anchor.md#同时保留两处增益)得 $C B^2\ell^\alpha g_s$。也可直接和 $y-z$ 作六点交换。当 $k=z$，同一交换给
$$
 G(z,y) C(2z+w-2y-x)\le
 C(2z-2y)C(z+w-y-x)+C(2z-y-x)C(2y-z-w).
$$
第一项至多 $C B^2 G B_s\ell^\alpha$，第二项同阶，用[近腿上界](../drift/cone.md#小锥和两端)及两宽度界。$k=w$ 对称。

## 先交换两枚，再交换一枚

用 $C(x+y-z-w)\gtrsim G B_s\ell^\alpha$，由[两近腿的点态下界](../pole/lattice.md#结论)。在
$$
                  C(P+Q-T-U)\,C(x+y-z-w)
$$
中，差向为 $x+i+y+j-z-w-a-b$。反向从 $x,i$ 发出的两条编号迹，它们的伙伴记为 $k,l$，其余为 $k',l'$，得到
$$
   C(P+Q-T-U)\, C(x+y-z-w)
     \ \le\ \sum_{\{k,l\}}
   C(P+y-z-w-k-l)\, C(x+Q-z-w-k'-l').
                                                                    \tag{6}
$$
这里只取实际配对的一组，故求和至多六项。无论 $z,w$ 的余标签分到哪一份，两份合起来恰有两个真二荷和两条普通腿在这一侧，和输入两因子相同。

第一因子再乘 $H(x,x)$，差向为 $i+y-k-l$。按[四端三角](../../switch/identity.md#四个外腿)，
$$
 C(P+y-z-w-k-l)H(x,x)
       \le C(P-N_k) C(2x+y-N_l)
                         + C(P-N_l) C(2x+y-N_k).
$$
第二因子同理乘 $H(y,y)$，把 $P,x$ 换成 $Q,y$，并把单个远端 $y$ 换成 $x$。$H(y,y)\asymp B^2\ell^\alpha$。两次用 (2)，再用 (3)、(5)，分别得到上界
$$
 \begin{aligned}
    C(P+y-z-w-k-l)&\lesssim
       \frac{B_s^4}{g}\,p^\alpha\,G d_s\,\ell^\alpha e_k e_l ,\\
    C(x+Q-z-w-k'-l')&\lesssim
       \frac{B^4}{G}\,h^\alpha\, B_s\,\ell^\alpha e_{k'} e_{l'} .
 \end{aligned}
$$
相乘时 $e_k e_l e_{k'} e_{l'}=s^{2\alpha}$。代入 (6) 后除去下界，利用 $B_s^4 g^{-1}s^{2\alpha}=s^{-2d}$，得 (1)。

## 同壳积分

对 $T,U$ 的另一因子有
$$
       C(T-U)\lesssim s^{-2d}(\ell/s)^{-2D_2}
                               \big(1+(|a-b|/s)^{-q}\big).
$$
具体地，和 $z-w$ 用六点交换，主项按普通 Wick；误差两份三点 $C(2z-w-b),C(2w-z-a)$ 各至多 $C g_s\ell^{-D_2}$，除以 $G(z,w)$ 即已够用。故
$$
  \frac{s^{4d} C(T-U) C(P+Q-T-U)}
                          {(ph)^\alpha R^{-2D_3}}
         \lesssim
       (\ell/s)^{-2D_2+\alpha}\big(1+(|a-b|/s)^{-q}\big).
$$
指数 $2D_2-\alpha=D_2+q<3$。两中心和另两枚标签各在各自的 $s$ 尺度小窗中取独立有界概率密度即得一致积分界。若由原格直接送入此积分，在重合格点将短距离以一格截下。具体地，上述证明的各个宽度因子 $r^\alpha$ 在格点用 $1/(b_r/g_r)$，$r$ 至少为一。相应下界用[任意宽度两近团](../pole/anchor.md#同时保留两处增益)及[一端宏观普通腿](../pole/mesoscopic.md#外端条件)，上界只用裂腿的原格版，望远镜的求和用[相对幂降](../pole/history.md#结论)。最后对 $(\ell/s)$ 的幂包络用 $b_\ell g_\ell/(b_sg_s)$，对 $|a-b|/s$ 用 $g_{1\vee|a-b|}/g_s$，正规变化允许任意小的幂损失。
