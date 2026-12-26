# 两枚普通腿作中介的真二荷 Gram 矩阵

**研究推导，待复核。** 使用三维最近邻零场自由 XY 和 $\beta_\chi$。本页几何估计只要求[普通盒和的超一次增长](history.md#普通增长超过一次时每个半径都是二荷近纪录)，写 $G,a_s,b_s,d_s=b_s/a_s$ 如该文。对由两枚正标签组成的表 $P,Q,T,S$，允许各自同址，记
$$
                       F(P,Q)=C(P-Q).
$$

## 有限图内积

用[双副本定向恒等式 (1)](../../switch/identity.md#定向数)，给各边的无向重数 $m$ 赋权 $Z^{-2}\prod_e(J_e/2)^{m_e}/m_e!$。令 $N_A(m)$ 为散度 $A$ 的定向数。取实 Hilbert 空间向量
$$
                   e=N_{P-Q},\qquad v_T=N_{P+Q-2T}.
$$
则
$$
 \boxed{\begin{aligned}
         (e,e)&=F(P,Q),\\
         (e,v_T)&=F(P,T)F(T,Q),\\
         (v_T,v_S)&=F(T,S) C(P+Q-T-S).
 \end{aligned}}                                                     \tag{1}
$$
这是 $[N_A N_B]=C((A+B)/2)C((A-B)/2)$ 的直接代入。特别不用除以 $N_{P-Q}$，也不要求 $T$ 两腿同点。$T=2z$ 的情形与[四外腿的一访](../../switch/identity.md#拆点与一次访问)相连，但 (1) 不主张同一对真实开迹的二访等式。固定各位置送自由盒极限，Gram 矩阵仍半正定。可以按任意一份 $P,Q$ 的联合概率对全部内积同时取平均，及按任意实权对 $v_T$ 线性组合。

## 一个带相对误差的两团分解

取 $P=x+x'$ 位于 $Q_p$，$Q=y+y'$ 位于 $w+Q_q$，$R=|w|$，$q\le R/10$。$T=u+v$ 位于 $s\le |u|,|v|\le 2s$，$S=i+j$ 在对应的 $t$ 壳。假设 $p,s,t,R$ 依次至少增大 $16$ 倍，$p,q\ge1$。记
$$
        L_s=\frac{b_s^2}{d_p d_s},\qquad B_t=\frac{b_R^2}{d_t d_q}.
$$
则逐点有
$$
  \boxed{\quad
    |C(P+Q-T-S)-F(P,T)F(Q,S)|
                 \lesssim (a_t/a_s)L_s B_t .
       \quad}                                                       \tag{2}
$$
这里 $a_t/a_s\lesssim s/t$。当 $T,S$ 都在同一 $s$ 壳，只有上界 $C(P+Q-T-S)\lesssim L_s B_s$，允许两组的标签相互重合。

以下先在有限图用[真实配对的分组上界](../stress/ring.md#保留真实配对)，再取热力学极限。[单端及双端的裂腿界 (3)](history.md#结论)给出
$$
 \begin{gathered}
     F(P,T)\lesssim L_s,\qquad
     F(P,S)\lesssim L_s(a_t/a_s)^2,\qquad
     F(P,u+i)\lesssim L_s a_t/a_s,\\
     F(Q,T), F(Q,S), F(Q,u+i)\lesssim B_t.
 \end{gathered}
$$
对 $C(P+Q-T-S)$，若 $P$ 两腿都配到 $T$，则代价至多 $F(P,T)F(Q,S)$。其它情况按 $P,Q$ 的实际伙伴分组，均由以上各式付余项。这也给同壳上界。

反向先由 Ginibre 得
$$
 C(P+Q-T-S)+C(P-Q-T+S)\ge 2 F(P,T)F(Q,S).
$$
故只须对异向的第二项证明相同的上界。若 $P$ 全配到 $T$，照旧付主项。若 $P$ 全配到 $Q$，代价至多
$$
            F(P,Q)F(T,S)
                      \lesssim \frac{b_R^2}{d_p d_q}
                                    \frac{b_t^2}{d_s d_t}
                      \lesssim L_s B_t(a_t/a_s)^2 .
$$
若只有一条 $P$ 至 $Q$ 的边，必有一条 $T$ 至 $S$ 的边。先抽后者，费用至多 $C a_t$。余表在重标号后为 $J=C(P-Q-u+i)$。此处若再抽一根普通腿，会失去近团或远团的二荷比。改对余表和 $x-y$ 用[差向交换 (3)](../../large-charge/dipole.md)，从差向的 $x'$ 出发，得
$$
    G_{xy} J\le F(P,Q) C(x+i-y-u)+F(P,y+u)F(Q,x+i).
$$
右边两项依次至多
$$
   C\frac{b_R^2}{d_p d_q} a_R a_s,
   \qquad C a_R a_s(d_s/d_p) B_t.
$$
因为 $d_t\lesssim d_s$，除去 $G_{xy}\asymp a_R$ 后两者均至多 $C L_s B_t/a_s$。乘回 $C a_t$ 得 (2)。

## 归一化及同壳积分

对每个 $s$ 取两枚腿的概率表 $\pi_s$，支于上述 $s$ 壳且逐项至多 $C_0 s^{-6}$。写
$$
 \begin{aligned}
  U_s(T)&=F(P,T)/L_s,& V_s(T)&=F(T,Q)/B_s,\\
  M_{st}(T,S)&=F(T,S)d_s d_t/b_t^2 &&(16s\le t),\\
       W_s&=a_s^{-2}\int v_T\,d\pi_s(T),&
        [f,g]_*&=(d_p d_q/b_R^2)(f,g).
 \end{aligned}
$$
字母 $U,V$ 在本页为标量。由 (1) 和 (2)，
$$
 \boxed{\begin{aligned}
    [e,e]_*&=F(P,Q)d_pd_q/b_R^2\lesssim1,\\
    [e,W_s]_*&=\int U_s(T)V_s(T)\,d\pi_s(T),\\
    [W_s,W_t]_*&=\iint U_s(T) M_{st}(T,S) V_t(S)\,d\pi_s(T)d\pi_t(S)
                                                        +O(s/t),\\
    [W_s,W_s]_*&\lesssim_{C_0} 1 .
 \end{aligned}}                                                     \tag{3}
$$
第三行的次序要求 $16s\le t$，内侧给 $U$，外侧给 $V$。最后一行用同壳上界和
$$
                    \iint F(T,S)\,d\pi_s(T)d\pi_s(S)\lesssim a_s^2 .
$$
这是两对普通二点的 Wick 上界和 $Q_{4s}$ 上的行和。故即使二荷维数等于 $3/2$，也不需要真二荷二点在接触附近一致可积。

## 有序极限的对称约束

给定有限个类型 $a$，每个壳可使用各类型的概率表 $\pi_{s,a}$。若在任意长、相邻倍率发散的有序壳列上，有同一有界矩阵 $K$ 使
$$
              [W_{s_i,a},W_{s_j,b}]_*=K_{ab}+o(1)
                           \qquad (i<j)
$$
对所选指标一致，则 $K$ 必须对称半正定。等价地，允许每个固定壳数先取一个有此内积的极限，再使壳数增大。取前后各 $n$ 个壳，各块中同类型向量取均值。由 (3) 对角上界，同一类型的两块均值之差在范数下趋于零。故前块 $a$ 与后块 $b$ 的内积也可换成后块 $a$ 与前块 $b$ 的内积，给出 $K_{ab}=K_{ba}$。此时同一块的均值 Gram 矩阵趋于 $K$。

特别当极限的三项乘积可以分开，$K_{ab}=u_a m_{ab} v_b$ 且各量严格正时，
$$
                     \frac{u_a}{u_b}\frac{v_b}{v_a}
                                  =\frac{m_{ba}}{m_{ab}}.           \tag{4}
$$
若 $m$ 不依赖内、外端，$u$ 只依赖内端且 $v$ 只依赖外端，而这些端可以独立变化，则所有 $u$ 互为正倍数，所有 $v$ 亦然。下一个问题是从壳的相对比例中读出实际二荷二点的尺度变化，不能直接用 (4) 认定端点范数。
