# 不交诱导图的近端排斥与随机割面的加厚

**研究推导，待复核。** 三维最近邻 $\beta_\chi$ 零场自由 XY，$G$ 为全格二点。$D,E$ 是不交点集，二点 $G^D,G^E$ 在各自以外补零。允许同时任意减弱各自的边。下文常数不随点集而变。

## 近端的一个乘积

存在 $\kappa,\delta>0$，当 $r\ge2$，
$$
     |x-i|,\ |y-j|\ge r,\qquad |i-j|\le r^\kappa
$$
时有
$$
   \boxed{\qquad G^D(x,i)G^E(y,j)
                    \le C r^{-\delta} G(x,i)G(y,j).
       \qquad}                                                     \tag{1}
$$
距离取最大范数，两个远端之间没有距离要求。只须证明左端正时的情形。先把两图看成互相断开的同一张图，按 Ginibre 恢复所有边得
$$
              G^D(x,i)G^E(y,j)\le C(x+y-i-j)
$$
其中 $C(P)$ 是全格单位角荷矩。按[逐次添荷 (4)](../../xy-threshold/dormant/ladder.md#比较一个增量)，对 $P=x+y-i-j$ 添加 $j-i$，
$$
    C(P)\le 9\, C(2j-2i) C(3j-3i)^{-1}\, H_{xy}(i),
          \qquad H_{xy}(i)=C(x+y-2i).
$$
由[倍荷比较](../../infrared/charged.md#证明)，$C(3j-3i)\ge G(i,j)^9$。又 $G(i,y)G(i,j)\le G(j,y)$。代入[远腿幂降](../drift/cone.md#全部方向和全部远腿的相对幂降)与 $G(i,j)\gtrsim(1+|i-j|)^{-2}$ 后，有
$$
                  C(P)\lesssim (1+|i-j|)^{20}
                                   r^{-\epsilon} G(x,i)G(y,j)
$$
其中 $|i-y|\ge r/2$ 对充分大 $r$ 成立。取 $\kappa<\epsilon/40$ 即得 (1)。

## 加厚后的入图概率

采用[逐点随机分区](../kelvin/random.md#一张补图的势)的 $w\ge0$，支于 $Q_{LR}$，$w_i\le R^{-3}$。记
$$
  a_R=X_R/R^3,\qquad A_R=X_R/R,\qquad
                  P_R=\sum_{\ell\le R}^{\rm dyad} X_\ell/\ell.
$$
平面片 $S=\{0\}\times[-R,R]^2$。存在固定 $\gamma>0$，对任意 $\varepsilon>0$，可在充分大的自由盒中选择随机分区 $D,E$，使每份实现有
$$
                   G(w,w)-G^D(w,w)\le C_L\varepsilon a_R .
$$
同时对每个 $j\in S$ 有
$$
 \boxed{\begin{aligned}
  \Pr\{&\exists\, i\in j+Q_{\lfloor R^\gamma\rfloor},\
          x\in\mathbb Z^3,\ |x-i|\ge R^{1/4},
                      \ G^D(x,i)\ge R^{-\gamma}G(x,i)\}\\
       &\hspace{25mm}\le C_L\,\frac{A_R}{\varepsilon P_R}.
 \end{aligned}}                                                     \tag{2}
$$
即同一分区既保留指定窗，又控制**所有远端**在 $D$ 中仍有足够大响应的点的加厚。右侧没有加厚体积。

在 $S$ 向两切向各拓宽 $2R$ 的片上取均匀概率 $u$。按所引分区，对所有 $j$ 同时有
$$
            \mathbb E[G(j,u)-G^E(j,u)]\le C_L a_R/\varepsilon .
$$
由该文的[面容量估计](../kelvin/random.md#正容量)，$G(j,u)\gtrsim P_R/R^2$。取 $r=R^{1/4}$，排除 $|y-j|<r$ 的项最多损失 $Cr/R^2$，由红外上界逐圈求和。又[所有半径的超三半下界](../growth.md)给 $P_R\gtrsim R^{1/2}$，故余下至少为 $cP_R/R^2$。

现在取 $4\gamma<\min(\kappa,\delta)$。只要 (2) 中的事件发生，取其中任意一对 $x,i$，对上述余下的**每个** $y$ 用 (1)，有
$$
                   G^E(j,y)\le C R^{\gamma-\delta/4}G(j,y).
$$
所以在该事件上 $G(j,u)-G^E(j,u)\gtrsim P_R/R^2$，取均值即得 (2)。有界 $R$ 可放大常数。此结论未排除通过割面时所有局部磁响应同时低于 $R^{-\gamma}$ 相对量级的情形。
