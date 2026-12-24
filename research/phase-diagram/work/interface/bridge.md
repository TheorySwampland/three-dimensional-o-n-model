# 分段读取净次数与增加耦合的梯度

**研究推导，待复核。** 先取任意有限连通图上零场 XY，边强 $J_e>0$。每条边只按一个方向书写，写 $d_e=\delta_x-\delta_y$ 对应于 $e=(x,y)$。记 $E_q=e^{\mathrm i q\cdot\theta}$，荷 $q$ 是整数表，以下均取其总和为零。

## 两个中点记录

取 $\beta>0$，以下 $A_s$ 用边强 $s J_e$，按整角 Fourier 展开
$$
   A_s(b)=\int E_{-b}
            \exp\left(s\sum_e J_e\cos(\nabla_e\theta)\right)d\theta ,
   \qquad G_s(b)=A_s(b)/A_s(0).
$$
$A_s$ 在零和整数表上严格正，$s>0$，且 $A_{s+t}=A_s*A_t$。取 $a=\beta/2$。中点无荷及有荷记录分别为
$$
    P(b)=\frac{A_a(b)^2}{A_\beta(0)},\qquad
    \mu_d(b)=\frac{A_a(b)A_a(b-d)}{A_\beta(0)} .
$$
前者为概率，后者总质量为 $G_\beta(d)$。写 $T_e$ 为把自变量加 $d_e$ 的测度推前，$\mathsf A$ 为有限非负测度的 Hellinger 亲和度。则
$$
 \boxed{\quad
   \mathsf A\big(\mu_{d+d_e}*P,\ T_e(\mu_{d-d_e}*P)\big)
                              \ge G_\beta(d)\,G_\beta(d_e).
 \quad}                                                             \tag{1}
$$
因此按计数测度取密度有
$$
  \boxed{\quad
     \left\|\sqrt{\mu_{d+d_e}*P}
              -\sqrt{T_e(\mu_{d-d_e}*P)}\right\|_2^2
               \le 2\partial_{\beta J_e}G_\beta(d).
  \quad}                                                            \tag{2}
$$
偏导只改这一条边的实际强度。将左侧按 $J_e$ 乘权再相加，就由 $2\partial_\beta G_\beta(d)$ 支配。式 (1) 涉及一份额外的独立同温无荷记录，下文给出它出现的原因。

### 证明

把两份 $\beta J$ 有向 Taylor 流按边叠加，保留每条无向边的总重数 $n_e$，给各副本编号。记 $N_q(n)$ 为独立均匀定向所有副本后散度恰为 $q$ 的概率。令
$$
                 w(n)=A_\beta(0)^{-2}
                       \prod_e\frac{(2\beta J_e)^{n_e}}{n_e!}.
$$
从两份流分别带荷 $u,v$ 的未归一化律得到的重数权为
$$
                  w(n) N_{u+v}(n)N_{u-v}(n).
$$
确实对每个副本，原始方向与反转第二份流以后的方向构成一对独立均匀符号，两个方向决定原来属于哪一份流。见[双定向展开](../../../ising-to-o-n/work/infrared/sharpness/flow.md)。

取两份重数测度，第一种 $(u,v)=(d+d_e,0)$，第二种 $(d-d_e,0)$。权分别为 $w N_{d+d_e}^2$ 及 $w N_{d-d_e}^2$。于是亲和度等于 $\sum_n w N_{d+d_e}N_{d-d_e}=G_\beta(d)G_\beta(d_e)$，最后读 $(u,v)=(d,d_e)$。

在任一份带荷 $u$ 的 Taylor 流内，等概率且独立地保留或丢弃每支箭头。保留的散度为 $b$ 的权就是 $\mu_u(b)$，因为两种箭头强度都减半。两份各作此操作再把所得散度相加，读到的就是 $\mu_u*P$，这里第二份无荷。给定总重数 $n$，把结果乘二再减去 $u$，恰为对 $n$ 任取独立均匀定向所得的散度。原来的箭头方向和所属流不再影响这个条件律。因而两种重数测度施加了同一个随机核，再经过同一个仿射变换。第二份多加的 $d_e$ 正好补齐两次中心化的差。亲和度在随机核下不减，得 (1)。用
$$
     2\partial_{\beta J_e} G_\beta(d)
          =G_\beta(d+d_e)+G_\beta(d-d_e)-2G_\beta(d)G_\beta(d_e)
$$
即得 (2)。这一步对任意一对中性荷 $d,e'$ 也成立，只须把 $d_e$ 换成 $e'$，偏导换成给 $\cos(e'\cdot\theta)$ 加系数后在零处的导数。

### 若只读一个中点

去掉 (1) 中两个卷积以后的较强式是
$$
  \mathsf A(\mu_{d+d_e},T_e\mu_{d-d_e})\ge G_\beta(d)G_\beta(d_e).       \tag{3}
$$
这还没有证明。写 $r_q(b)=A_a(b-q)/A_a(b)$。其左侧恰为
$$
   \sum_b\frac{\sqrt{A_a(b)A_a(b-d)A_a(b-d_e)A_a(b-d-d_e)}}
                                  {A_\beta(0)}
            =\mathsf A(\mu_d,T_e\mu_d).
$$
而去掉卷积后的 (2) 左侧是
$$
          \sum_b \mu_d(b)
              \left(\sqrt{r_{d_e}(b-d)}-\sqrt{r_{d_e}(b)}\right)^2 .
$$
这会把温度导数直接用来控制移动一枚荷时每条邻边的似然比变化。只抽第一份流的箭头时，在给定两份流的无向总重数后，还需知道哪些箭头属于第一份，所以上面的随机核理由不能直接使用。

## 不加卷积而改读数时刻

仍在实际边强 $\beta J$ 的同一图上。给真空有向流的每支箭头附独立均匀时刻，区间为 $[0,\beta]$。记 $b_s$ 为截至 $s$ 的散度。对 $0<s<\beta$，
$$
       P_s(b)=\Pr(b_s=b)
                  =\frac{A_s(b)A_{\beta-s}(b)}{A_\beta(0)},\qquad
       R_d^s(b)=\frac{A_s(b-d)}{A_s(b)} .
$$
分母在正时刻严格正。$P_a=P$。$b_\beta=0$，$R_d^\beta(0)=G_\beta(d)$。对 $0<s<t\le\beta$，给定 $b_t=b$ 及以后的全部增量，更早的次数等于 $c$ 的概率是
$$
                     \frac{A_s(c)A_{t-s}(b-c)}{A_t(b)} .
$$
由卷积式立刻有
$$
         \mathbb E\big[R_d^s(b_s)\mid b_t,\ \text{以后增量}\big]
                                         =R_d^t(b_t).                \tag{4}
$$
因此沿时刻从 $\beta$ 降到 $a$ 得到非负鞅。尤其在任意 $a\le s\le\beta$，
$$
           \mathbb E_{P_s} R_d^s=G_\beta(d),\qquad
           \mathbb E_{P_s} (R_d^s)^2\le1 .
$$
二阶界在 $a$ 处取等号。第一项的平均始终用同一实际温度的有向流，不需要对全图乘变温的似然比。

对每条边的两个符号 $\xi=\pm d_e$，设
$$
 \mathcal D_{s,d,\xi}
        =\sum_b P_s(b) R_d^s(b)
           \left(\sqrt{R_\xi^s(b-d)}-\sqrt{R_\xi^s(b)}\right)^2 .
$$
则
$$
 \boxed{\qquad
    \int_{\beta/2}^{\beta} \sum_e J_e
               \sum_{\xi=\pm d_e}\mathcal D_{s,d,\xi}\,ds
        \le 2 G_\beta(d)\log\frac1{G_\beta(d)} .
 \qquad}                                                             \tag{5}
$$
这里被积项在 $s=a$ 就是 (3) 后的未加卷积平方梯度。上界只是时间积分，并不控制指定的中点。

### 熵的计算

反读时间时，当前为 $b$，在时刻 $s$ 朝 $b-\xi$ 的速率是 $J_e R_\xi^s(b)/2$，由 (4) 前的条件概率对时间差取一阶项即得。写 $r=R_d^s(b)$、$r'=R_d^s(b-\xi)$。有
$$
        R_\xi^s(b)r'=R_\xi^s(b-d) r.
$$
故 $\mathcal D_{s,d,\xi}=\mathbb E_{P_s}[R_\xi^s(b)(\sqrt{r'}-\sqrt r)^2]$。取凸函数 $H(u)=u\log u$，有
$$
              H(v)-H(u)-H'(u)(v-u)
                       \ge(\sqrt v-\sqrt u)^2,\qquad u,v>0.
$$
除以 $u$ 后差为 $2\sqrt{v/u}\,[\sqrt{v/u}\log\sqrt{v/u}-\sqrt{v/u}+1]$。将这个不等式用于反向鞅的每次跳跃，则速率乘右侧再积分的期望不超过两端 $H$ 期望之差。

为明确后一步，只需把 $[a,\beta]$ 作二进细分，按反向次序对相邻时刻使用凸函数不等式，线性项由 (4) 取平均为零。$H'(r)$ 不有界时由截断或用 $\mathbb E[|H'(r)|r]<\infty$ 处理。区间左、右端期望为
$$
          \mathbb E_P[r_d\log r_d]=0,\qquad
                     G_\beta(d)\log G_\beta(d).
$$
前者来自 $b\mapsto d-b$，因权 $P r_d$ 不变而对数变号。对第一项的可积性也可用 $\mathbb E_P r_d^2=1$。每个细分区间只保留其中有恰一支箭头的情形，再先只读当前 $b$ 属任意固定有限集。条件公式给单箭概率为网格宽乘相应速率加一致的二阶余项，因 $s\ge a>0$。Riemann 求和后放开有限集得 (5)。

还可用 $u^2$ 代替 $H$，得到
$$
    \int_a^\beta\sum_e J_e\sum_{\xi=\pm d_e}
          \mathbb E_{P_s}\!\left[
               R_\xi^s(b)(R_d^s(b-\xi)-R_d^s(b))^2\right]ds
                           \le 2(1-G_\beta(d)^2).
$$
本页没有用预设的带源随机路径热力学极限，也没有将有限图中的 $A_s$ 之比认作在全格上改变无穷多边得到的 Radon–Nikodym 导数。
