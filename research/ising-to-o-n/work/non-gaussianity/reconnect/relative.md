# 两条同向臂的一访与单桥一访的相对差

**研究推导，待复核。** 先在有限零场铁磁单位球面图上，固定有限 $N\ge3$。取任意两枚非负窗 $P,U$。记 $z=s^1+\mathrm i s^2$，$V(P,U)=\langle z_P\bar z_U\rangle$。取[普通桥时间](../traceaxis/active.md#普通链的绝对时间)，$\mu_{P,U}$ 是质量 $V(P,U)$ 的单桥测度，$\Pi$ 是同图上两条指定 $P\to U$ 桥的未归一测度。给定格点 $i$，记
$$
       \theta_{F,G}=\int T_i\,d\mu_{F,G}
                =\tfrac12\langle z_i^2\bar z_F\bar z_G\rangle ,
         \qquad
       S=V(P,U)^2-\int d\Pi
                =V(P,U)^2-\tfrac12\langle z_P^2\bar z_U^2\rangle .
$$

## 任意有限图上的相对误差

有
$$
    \boxed{\quad
       -4\sqrt S\,\theta_{P,U}
           \le \int T_i^1\,d\Pi-V(P,U)\theta_{P,U}
           \le 2\sqrt S\,\theta_{P,U}.
       \quad}                                                       \tag{1}
$$
如果 $V(P,U)>0$ 且 $S=o(V(P,U)^2)$，单桥与双桥各按总质量归一以后，第一条臂在每一点的一访时间相对误差均至多 $O(\sqrt S/V(P,U))$。若要改用访问指示，还须计入两条臂同时到访时的时间分配，见下文。

令
$$
         \xi=e_1+\mathrm i e_2,\qquad
         \omega=e_1+\mathrm i e_3,\qquad
         \omega'=e_1-\mathrm i e_3,
$$
取 $x,y>0$，置 $Z=x\,\omega\cdot s_P+y\,\omega'\cdot s_U$。用[两次偏导的交错](clock.md#一次时间和同点)
$$
        F_j(v)=(-\mathrm i)^j\left\langle
                    z_i^j e^{-\mathrm i v Z}\right\rangle ,
                         \qquad 0\le j\le2 .
$$
可先取连通图和非零窗。沿用[两侧都保留的交错](../replica/mirror.md#只有有限个根可以例外)，在实稳定逼近上将 $F_0$ 及 $v^{-2}F_2$ 各自除以常数项，分别写作
$\prod_k(1-\lambda_k v^2)$ 和 $\prod_k(1-\lambda'_k v^2)$。各列非负降序，缺位补零，有
$$
               \lambda_{k+2}\le\lambda'_k\le\lambda_k .
$$
于是
$$
          0\le\sum_k(\lambda_k-\lambda'_k)
                  \le 2\sqrt{\sum_k\lambda_k^2}.
$$
对 $F_0$，由 $\omega,\omega'$ 自乘为零、两者内积为二，
$$
     [v^2]F_0=-xy V(P,U),\qquad
     [v^4]F_0=\tfrac{x^2 y^2}4\langle z_P^2\bar z_U^2\rangle .
$$
因此 $\sum_k\lambda_k^2$ 的极限为 $x^2 y^2 S$。而
$$
       A=[v^2]F_2=\tfrac14
            \left(x^2\theta_{P,P}+2xy\theta_{P,U}
                                  +y^2\theta_{U,U}\right)
$$
由[无迹矩阵切口 (1)](../tensor/cut.md#原格点恒等式)，两端取 $\omega/\sqrt2,\omega'/\sqrt2$，标记为 $\xi\xi^{\mathsf T}$。故取限给
$$
       0\ \le\ [v^4]F_2-[v^2]F_2[v^2]F_0\ \le\ 2xy\sqrt S\, A .
                                                                    \tag{2}
$$

中式每个单项式都含 $xy$，因为未切入标记的桥必须连接 $\omega$ 和 $\omega'$。除去 $xy$ 后写作 $u x^2+v_1 xy+w y^2$。其中
$$
                 v_1=\tfrac12\left(
                   V(P,U)\theta_{P,U}-\int T_i^1\,d\Pi\right).
$$
确实 $[x^2y^2v^4]F_2$ 为 $-1/4$ 乘
$\langle z_i^2(\omega\cdot s_P)^2(\omega'\cdot s_U)^2\rangle$，两端各两枚共有两种跨向配对，每种可选两条桥中的任一条作标记。每项的未切桥颜色为一，已切桥颜色为 $1/2$。这给出上述等式。

在 (2) 各取一端趋零得 $0\le u\le\sqrt S\,\theta_{P,P}/2$，$0\le w\le\sqrt S\,\theta_{U,U}/2$。再用 $x/y=\sqrt{\theta_{U,U}/\theta_{P,P}}$，得到
$$
     -\sqrt S\,\sqrt{\theta_{P,P}\theta_{U,U}}
       \le v_1\le
          \sqrt S\left(\theta_{P,U}+\sqrt{\theta_{P,P}\theta_{U,U}}\right).
$$
固定两根在 $i$ 的[二荷锥](../tensor/cut.md#余图中的活动端符号)给
$\sqrt{\theta_{P,P}\theta_{U,U}}\le\theta_{P,U}$，即得 (1)。零窗及不连通图可用连续性去掉假设。

给 $\kappa=N/2$，记 $I_i^a=\mathbf1_{\{T_i^a>0\}}$。由[钉点处的分配 (4)](pin.md#真实时间在钉点的分配)，
$$
     \int I_i^1\,d\Pi=(\kappa+1)\int T_i^1\,d\Pi
                           +\frac{1}{\kappa+2}\int I_i^1 I_i^2\,d\Pi,
       \qquad
     \int I_i\,d\mu_{P,U}=(\kappa+1)\theta_{P,U}.
$$
故访问指示也有 (1) 的相对误差估计，但右端须多加 $C_N\theta_{P,U}^2$，用[钉点处的共同访问 (1)](pin.md#钉住一个自旋给出的最优共同访问界)即可。该项在下述大尺度分离情形可忽略。

## 正牛顿分支的一访下界

采用[两条同向真实臂](clock.md#结论)的三维最近邻、偶周期磁化率端点 $\beta_*$、$\limsup Rg_R>0$ 和同页的 $P,U=v_R,i,t,R,b_t$。记 $A_0=\lim t g_t>0$。先取热力学极限，再令 $t\to\infty$。则
$$
      \boxed{\qquad
         \frac{\theta_{P,U}}{b_t}
          =\frac{2\pi A_0}{\sqrt2}\sum_x P(x)\frac{t}{|i-x|}
                           +o(1) ,
         \qquad V(P,U)=2\pi A_0+o(1).
               \qquad}                                              \tag{3}
$$
这里 $|i-x|$ 取欧氏长度，误差对 $R\ge32t$ 及所有上述 $P,i$ 一致。故只要 $\sqrt S\le V(P,U)/8$，对所有充分大的 $t$ 有
$$
             \int T_i^1\,d\Pi\asymp b_t .
$$
由 (1) 只需证明 (3)。

第二式由牛顿极限和[正壳规范](prefix.md)直接得出，牛顿壳势在内部恒为 $2\pi$。第一式先取 $R/t$ 为固定常数，由[分离磁链 (2)](../tensor/apply.md#结论)及[二荷标定 (3)](../plateau/drift.md#固定平滑的反射替换)即得。确实 $t^{-1} U$ 定标后是有限密度窗，$P$ 可逐点固定。三处始终分离，故其极限是 $\alpha A_0$ 乘两份牛顿势，$\alpha=1/\sqrt2$。对 $U$ 的一份仍为 $2\pi$。对 $P$ 则按位置求和。

一般情形设 $r=2^{10}t$，只须看 $R\ge r$。用 $Y=\bar z_P z_i^2$，六张距离原点 $r/2$ 的坐标面上的反射平方至多为 $C b_t^2/t$。展开 $P$ 和镜像后，各位置都在固定倍率的 $t$ 级分离区内，故由[逐腿分离界 (1)](../twoplane/envelope.md#分离多点)得到这一点。于是由[局部读数的通量 (6)](../arrival/weight.md#读出盒缝的局部函数)，
$$
          |\theta_{P,U}-\theta_{P,v_r}|
                 \lesssim b_t\sqrt{\mathcal E(r,R)}=o(b_t).
$$
最后一步用[壳通量](prefix.md#结论)的端点尾和及横向零动量单调收敛。这证明 (3)。

取 $D$ 为上述壳内直径不超过 $t/100$、有至少 $c t^3$ 点的格盒。于是当 $\sqrt S\le V(P,U)/8$ 时，[一臂的独立命中 (6)–(7)](clock.md#一条臂有可观时间时的独立命中)给
$$
          \Pi\{L_D\ge c_1 m_t\}\gtrsim1,\qquad
                     (\Pi\otimes\nu)\{I>0\}\gtrsim1 .
$$
第一项用一、二阶矩和 $\Pi$ 总质量有界，第二项直接代入全事件即可。这里是非消失的常数下界。还未得到很多层都缺少时间的事件上界，也未对[删前缀比较](hazard.md#内盒尾部的充分条件)中的随机分母作截断。
