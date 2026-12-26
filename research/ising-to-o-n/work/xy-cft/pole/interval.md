# 两个实际中间半径上的二荷内积

**研究推导，待复核。** 三维最近邻零场自由 XY，固定 $\beta_\chi$。使用[裂腿](history.md)的 $a_s,b_s,d_s$，设普通盒和有统一超一次增长。位置对 $P$ 允许同点，记 $d(P)=d_l$，$l$ 为直径与一的较大者。$F(P,Q)=C(P-Q)$。所有式子在原格上给出。

## 四个窄团的相对误差

设 $P=x+x'$ 在原点的 $s/16$ 邻域，$Q=y+y'$ 在 $R e_1$ 的 $R/16$ 邻域，$T=z+z'$ 在 $s$ 到 $2s$ 壳内，$S=w+w'$ 在 $t$ 到 $2t$ 壳内。$C_0s\le t,16t\le R$，$C_0$ 取充分大固定数。允许各团的两腿任意接近。则
$$
 \boxed{\quad
     |C(P+Q-T-S)-F(P,T)F(Q,S)|
          \lesssim \frac{a_t}{a_s}
                \frac{b_s^2 b_R^2}{d(P)d(Q)d(T)d(S)} .
          \quad}                                                    \tag{1}
$$
固定倍率移动各壳并相应加大间隔亦可。这比[普通中介 (2)](gram.md#一个带相对误差的两团分解)保留了 $T,S$ 各自的真实宽度。

对任意两团 $P=a+a', Q=c+c'$ 及一对普通腿 $i,j$，有
$$
  |G_{ac} C(P-Q+i-j)-F(P,Q)C(a-c+i-j)|
                 \le F(P,c+j)F(Q,a+i).                             \tag{2}
$$
按[六点交换 (7)](../../large-charge/pointmirror.md#两个方向的六点交换)的证明，两份输入中从差向 $a'$ 出发，另一个可选终点为 $c'$ 以外的一枚普通腿，在两个方向所得余项相同。这里 $a'$ 不必等于 $a$，$c'$ 也不必等于 $c$。

用辅助表 $x+y-z-w$，记其读数为 $B$。由普通 Wick 和反取一对的 Ginibre，
$$
         B=G_{xz}G_{yw}+O(a_R a_t),\qquad B\asymp a_R a_s .
$$
令
$$
 \begin{array}{ll}
 J_1=C(x+Q-z-S),& J_2=C(P+y-T-w),\\
 J_3=C(x+Q-T-w),& J_4=C(P+y-z-S).
 \end{array}
$$
从差向 $x'$ 出发交换 $P+Q-T-S$ 和辅助表，反向则在 $J_1,J_2$ 中从 $y'$ 出发。有
$$
            |C(P+Q-T-S)B-J_1J_2|\le J_3J_4 .                         \tag{3}
$$
四个 $J$ 都能用 (2) 一次。下式逐个保留 $d(P)$ 等因子，统一用[单端和双端上界 (3)](history.md#结论)，
$$
 \begin{aligned}
  |G_{yw}J_1-F(Q,S)B|&\le F(Q,w+z)F(S,y+x)
    \lesssim \frac{b_R^2}{d(Q)d_t}\frac{a_R b_t}{d(S)},\\
  |G_{xz}J_2-F(P,T)B|&\le F(P,z+w)F(T,x+y)
    \lesssim \frac{a_t b_s}{d(P)}\frac{a_R b_s}{d(T)}.
 \end{aligned}
$$
两行分别除去 $G_{yw},G_{xz}$ 后，误差所付均是 $a_t/a_s$ 乘该行主项的自然上界。

另两行用 $d_t\lesssim d_s$，
$$
 \begin{aligned}
   G_{yz}J_3&\le F(Q,T)B+F(Q,z+w)F(T,y+x)\\
       &\lesssim \frac{b_R^2 a_R}{d(Q)d(T)}(a_s+b_s/d_t)
        \lesssim \frac{b_R^2 a_R b_s}{d(Q)d(T)d_t},\\
   G_{xw}J_4&\le F(P,S)B+F(P,w+z)F(S,x+y)\\
       &\lesssim \frac{a_R b_t}{d(P)d(S)}(a_s b_t+a_t b_s)
        \lesssim \frac{a_R b_t a_t b_s}{d(P)d(S)} .
 \end{aligned}
$$
所以 $J_3J_4/B$ 亦符合 (1)。由 (3) 证毕。

## 同壳真中介的统一格点版

现在再假设磁场有非零全格距极限。$D_2=q+\alpha\le3/2$，$q=2\Delta$。取 $T=2z, S=2w$，$z,w$ 均在 $s e_3$ 的 $c_0 s$ 邻域，$c_0$ 充分小，$s\le c_0 R$，$P,Q$ 的第一枚腿分别在 $0, R e_1$，另一枚各距第一枚至多 $c_0s$。则 $l=1\vee|z-w|$ 时有
$$
      C(P+Q-2z-2w)\lesssim
               \frac{b_s^2 b_R^2}{d(P)d(Q)}\frac{d_s}{d_l}.           \tag{4}
$$
这是[连续同壳界 (2)](pinned.md#同壳上界)的原格版本。关键的分母改用[逐点下界 (1)](lattice.md#结论)，
$$
                 F(x+y,z+w)\gtrsim a_R b_s/d_l .
$$
按该文 (4) 的两条交换，分别有
$$
 \begin{aligned}
     C(P+y-z-2w)&\lesssim (a_R b_s^2/d(P))(d_s/d_l),\\
     C(Q+x-2z-w)&\lesssim (b_R^2 a_s/d(Q))(d_s/d_l).
 \end{aligned}
$$
具体地，第一行的辅助点 $a$ 取 $s e_3/4$ 的最近格点。分开 $P+a$ 和 $z+2w$ 的镜面上，前者的反射平方范数至多 $C b_s^2 a_s/d(P)^2$，后者至多 $C b_s^4/(d_l^2 a_s)$，由同号三边乘积。另两项 $F(P,2w)F(y+a,z+w)$ 和 $F(P,z+w)F(y+a,2w)$ 各至多 $C a_R b_s^3/(d(P)d_l)$。除去 $G(a,w)\asymp a_s$ 即得。第二行用 (2)，两项各至多 $C a_R b_R^2 b_s/(d(Q)d_l)$。二式相乘除去分母，给出 (4)，$z=w$ 时保留所有编号即可。

## 两种平均向量

取两端 $P=2\cdot0,Q=2Re_1$，在[有限图内积 (1)](gram.md#有限图内积)中除去 $b_R^2$，以下用 $[\ ,\ ]$ 表这个单位，故 $[e,e]=1$。取普通中介 $T_s$ 为 $s$ 的固定倍环内两点，联合概率质量至多 $C s^{-6}$，真中介为 $2z_s$，按 (4) 的小盒取概率质量至多 $C s^{-3}$。分别记
$$
      U_s=a_s^{-2}\operatorname{av} v_{T_s},\qquad
      W_s=b_s^{-2}\operatorname{av} v_{2z_s}.
$$
对 $1\ll s\ll R$，二者范数均有统一上界。前者用[普通同壳积分 (3)](gram.md#归一化及同壳积分)，后者由 (4)，
$$
    [W_s,W_s]\lesssim
        s^{-3}\sum_{l=1}^{C s} l^2
             \frac{b_l^2}{b_s^2}\frac{d_s}{d_l}
        =s^{-3}\sum_{l=1}^{C s} l^2\frac{a_l b_l}{a_s b_s}
        \lesssim1 .
$$
末步只需[二荷相对指数 (2)](exponent.md#结论)和普通二点正规变化，因 $q+D_2<3$。这一步允许 $D_2=3/2$。

对分开两壳的任意两类中介，(1) 和 $F(T,S)\lesssim b_t^2/(d(T)d(S))$ 给出按序的三个因子 $F(P,T)F(T,S)F(S,Q)$，取对应的归一化及平均后误差 $O(a_t/a_s)$。真中介时 $d(T)=d_1$ 为正常数，普通中介宽度小于壳半径时用 $d_s\lesssim d(T)$ 即足够。
