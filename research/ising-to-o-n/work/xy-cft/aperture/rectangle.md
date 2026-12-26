# 镜距和窗宽的二维轮廓

**原格条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，设[全格距非零磁极限 W](../normalization.md)、[标准柱曲率 H](../../os/vector/twist.md)。取[同号团主幂](../multiplication/exponent.md)的记号
$$
       N_j(h,t)=\|U_t^j\|_{\vartheta_h},\qquad
       A_j(h,t)=N_j(h,t)/a_t^j ,
$$
其中 $U_t$ 是 $Q_t$ 上的复磁平均，$a_t^2=G_\infty(0,te_1)$，$\vartheta_h$ 是关于第一坐标 $h$ 的格点反射。这里把[不同宽度的镜距比](../multiplication/transfer.md#沿固定镜面加倍窗宽)用于两种比例都变动的情形。只要荷数处有严格间隙，在小矩形上两个自变量的变化量就可相加。镜距可能有很陡的变化，先用单调性把这些区间拉开。

## 结论

取 $M\to\infty$，$s=s(M)$ 为整数，固定 $B>0$ 且 $s M^{-B}\to\infty$。令
$$
     h=\lfloor s M^{-u}\rfloor,\qquad t=\lfloor s M^{-v}\rfloor,
                      \qquad 0\le u\le v\le B .
$$
可提子列并对每个 $M$ 取同一组连续严格递增满射 $u_M:[0,1]\to[0,B]$，使 $u_M\to u_*$ 一致，$u_*$ 不减而且 Lipschitz。以 $u=u_M(w)$ 代入，则
$$
    -\log_M A_j(h,t)\ \longrightarrow\ F_j(w,v)
                  \qquad (0\le w\le1,\ u_*(w)<v\le B)              \tag{1}
$$
于每个紧集上一致。$F_0=0$，各阶在 $v=u_*(w)$ 连续延拓为零。允许 $u_*$ 的水平区间，故不预设按原来 $u$ 取极限后连续。

记 $X_j=F_j-F_{j-1}$，$\Delta$ 为磁维数，$\lambda_j,p_j$ 为[硬壳一致指数和同号团主幂](slope.md)。在定义域内有
$$
 \begin{aligned}
    \lambda_j(v-u_*(w))&\le F_j(w,v)\le p_j(v-u_*(w)),\qquad X_j\le X_{j+1},\\
    \Delta (v'-v)&\le X_j(w,v')-X_j(w,v)
                \le (2j-1)\Delta(v'-v) && (v\le v'),\\
    F_j(w,v)-F_j(w',v)&\ge\lambda_j[u_*(w')-u_*(w)] && (w\le w').
 \end{aligned}                                                      \tag{2}
$$
最后一式是固定**实际窗宽**较远与较近镜距之间的比较。对每个固定 $j\ge1$，若闭矩形 $I\times J$ 落在
$$
                  v>u_*(w),\qquad X_j(w,v)<X_{j+1}(w,v)
$$
之内，则
$$
  \boxed{\qquad F_j(w,v)+F_j(w',v')
                       =F_j(w',v)+F_j(w,v')
                   \qquad (w,w'\in I,\ v,v'\in J).\qquad}          \tag{3}
$$
即 $\partial_w\partial_v F_j$ 在上述开集内按分布为零。还可用局部开矩形作任意有限次拼接。

## 拉开镜距的变化

先在 $v<u$ 的区域把每个 $-\log_M A_j$ 延为 $-\log_M A_j(t,t)$。事实上
$$
 c_j\le A_j(t,t)\le C_j,\qquad
 c_{j,\epsilon}(t/h)^{p_j+\epsilon}\le A_j(h,t)\le C_j
                              \quad(h\ge t).
$$
上界可用复 Wick，下界用[单端的原格下界 (1)](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)及镜距单调补齐有界倍率；这里该文的 (1) 在页首。沿每个固定 $v$，表随 $u$ 不增，总变化量以常数 $C_{j,B}$ 控制。对整数镜距减少一格的单步跳幅是 $o(1)$，一致于 $u,v$。确实 $h\mapsto\log N_j(h,t)$ 在 $h\ge t$ 上不增且凸，由[正转移压缩](../twoleg/height.md#选择镜距)。若 $h\ge2t$ 可用整个 $[t,h]$ 上的割线控制从 $h$ 到 $h+1$ 的跳幅，除以 $\log M$ 后至多 $C_{j,B}/t$。若 $t\le h<2t$ 只须有界倍率的两向常数。因而在 $u$ 上作连续线性插值，原值的一致误差是 $o(1)$。

还需要窗宽方向的统一连续性。固定 $u$，在 $h\ge C_*\max(t,t')$ 上用[逐腿换宽](../twoleg/width.md#两团的后果)，给出
$$
   |\log_M A_j(h,t)-\log_M A_j(h,t')|
                     \le C_j |v-v'|+C_j/\log M .
$$
碰到 $t\asymp h$ 或延拓区时，经 $t=\lfloor h/C_*\rfloor$ 接到固定倍率两向常数即可。对 $a_t$ 的估计用正规变化。取整误差因最小半径趋于无穷而不影响上式。

枚举所有 $j\ge1$ 与 $[0,B]$ 中有理 $v$ 的组合，记插值后的相应单调函数为 $b_i(u)$，其变差上界为 $C_i$。将
$$
          u+\sum_{i\ge1} 2^{-i}
                    [b_i(0)-b_i(u)]/(1+C_i)
$$
除以它在 $B$ 的值，得连续严格递增满射 $[0,B]\to[0,1]$。其反函数就是 $u_M$。它与每个固定 $b_i\circ u_M$ 都有不依赖 $M$ 的 Lipschitz 常数。对这些函数取共同一致收敛子列，再按 $v$ 的有限网格逼近，即有 (1) 及所述连续性。此处不同 $v$ 的 Lipschitz 常数在 $w$ 上不必一致。

(2) 首行由[同号团宽度轮廓 (2)](../twoleg/profile.md#同一张表上的轮廓)的证明得到，该处只用单个镜距时的硬壳上盖、单端下界及相邻阶对数凹。第二行用[同侧费用的离散增量 (7)](angle.md#同侧费用的离散增量)，因 $v$ 变为 $v'$ 时，将 $a_h^j$ 换成 $a_t^j$ 在每个 $X_j$ 中多出 $\Delta(v'-v)$。这两项比较只须 $v,v'>u_*(w)$，至边界取连续延拓。

## 按一段实际镜距收费

记较近镜距为 $h$，较远为 $H_0$，并固定宽度 $t$。设沿 (1) 的参数有
$$
                \log_M(H_0/h)\longrightarrow b>0,
           \qquad \liminf\log_M(h/t)>0 .
$$
任取 $0<\epsilon<b/2$，令 $r=\lfloor h M^\epsilon\rfloor$，$R=\lfloor H_0/16\rfloor$，$Z=U_t^j$。按[自由盒的一阶预测 (1)](../screen/period.md)，
$$
      N_j(H_0,t)\le C m_R(Z),\qquad
       m_R(Z)\le C W_j(r,R)m_r(Z),                                  \tag{4}
$$
其中 $m_R(Z)=E_{Q_{4R}}^{\rm free}|E[Z\mid \partial Q_R]|$。后式先把 $Z$ 换成在 $\partial Q_r$ 上的预测，再对其共同转角用[任意外表的 (2)](../wire.md#两张角表的共同转角)。对内层预测的模取平均时把 $Q_{4r}$ 出边切断，所付的固定常数由前引分离盒的删边证明给出。此处不用正场检验。

由同一[分离盒估计](../screen/period.md)第二行，对任意固定 $a>0$，
$$
        m_r(Z)\le C_a\left[(t/r)^a C_j a_t^j+
                \max_{2t\le l\le r}(l/r)^a N_j(l,t)\right].
$$
其中 $m_t(Z)\le C_j a_t^j$ 可直接用自由盒中绝对矩与全格 Wick。$l\ge h$ 时按单调性只付 $N_j(h,t)$，$l<h$ 及首项均至多付 $C_j M^{-a\epsilon+o(1)}a_t^j$。先给定 $\epsilon$，再取 $a\epsilon>(p_j+1)B+1$，即可用原格下界吸收到 $N_j(h,t)$。故 (4) 给
$$
                   N_j(H_0,t)\le C_{j,\epsilon,B}
                                        W_j(r,R)N_j(h,t).
$$
将 $W_j$ 按任一小于 $\lambda_j$ 的正幂估计，取对数极限，再送 $\epsilon\downarrow0$ 得 (2) 末行。$b=0$ 时只用镜距单调性，$h$ 所在的参数若在对角线上则用 (2) 首行。

## 在严格间隙中传递

设矩形上间隙 $X_{j+1}-X_j$ 的最小值为 $\eta>0$。取定两个 $v,v'\in J$，若 $w$ 在 $I$ 中固定，则宽度指数位于两者之间的全部宽度上
$$
   \frac{N_{j-1}(h,t)N_{j+1}(h,t)}{N_j(h,t)^2}
                              \le M^{-\eta+o(1)} .
$$
同一个镜面上把窗宽逐次改变至多二倍。每一步把相邻阶的单宽度比用[两团同宽度比较](../twoleg/width.md#两团的后果)补到不同宽度的比，损失固定倍。用[累积夹角 (2)](../twoleg/angle.md#夹角)知，两端归一化向量的距离至多 $M^{-\eta+o(1)}$，因步数只有 $O_B(\log M)$。这里 $o(1)$ 在矩形上一致。

把 $I$ 固定地分成有限段，使每段两端 $w_1\le w_2$ 的两份 $F_j$ 变化均小于 $\eta/3$。$w_2$ 对应较近镜面，镜距记 $h_2$，较远者记 $h_1$。由正转移收缩，先在近镜面归一化的两个向量到远镜面的范数之差至多为上述距离。因此
$$
   \left|\frac{N_j(h_1,t)}{N_j(h_2,t)}
               -\frac{N_j(h_1,t')}{N_j(h_2,t')}\right|
                                      \le M^{-\eta+o(1)} .
$$
两项各至少为 $M^{-\eta/3-o(1)}$，故其比趋于一。取对数并沿分段相加即得 (3)。

## 对单一荷数的后果

设在整个开三角形 $0<w<1,\ u_*(w)<v<B$ 上某个 $j$ 有 $X_j<X_{j+1}$。则存在函数 $P_j$ 满足
$$
          F_j(w,v)=P_j(v)-P_j(u_*(w)),\qquad
          \lambda_j(y-x)\le P_j(y)-P_j(x)\le p_j(y-x)
                                  \quad(0\le x<y\le B).             \tag{5}
$$
确实在 (3) 中，一端取 $w=0$，另一宽度取 $v'=u_*(w)$，由内部矩形取极限。故可设 $P_j(v)=F_j(0,v)$。若 $u_*(w)=0$，可由 $v'\downarrow0$ 得同式。若有端点平台使三角形在该处为空，则在对角线两侧均为零。末两界由 (2) 首行及 $u_*$ 满射。此时 (2) 最后一行的收费可以转到窗宽方向，而且这个荷数没有镜距跳变。

(5) 要求的是本荷在整个参数区间有严格间隙。若仅在部分开集成立，(3) 只给该处的两项分解。尚不能对沿着接触边界移动的两个端点分别求偏导数，因而没有对所有荷数证明 (5) 的窗宽下界，也没有排除[坏纪录需要的接触](../twoleg/profile.md#排除整段严格间隙)。
