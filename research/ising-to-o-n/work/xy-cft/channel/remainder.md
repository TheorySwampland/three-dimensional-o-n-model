# 任意体积的无迹扰动有三阶以上的幂次余项

**条件定理，研究推导待复核。** 在三维零场自由 XY 的 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。沿用[三阶压强](bulk.md)的局部模板、中心化和边长 $N$ 的立方。记 $D=\sum F_x$、$P=\sum G_x$，$F_x$ 属于空间二类，两者均在内部同时反号下不变，模有界，允许逐格改变。存在 $\epsilon>0$，使均匀于 $N$ 和所有上述模板，
$$
 \boxed{\quad
   \left|\log E e^{uD+vP}
     -\tfrac12 u^2 E D^2-\tfrac16 u^3 E D^3
                     -uv E[D P]\right|
          \le C N^3 w^{3+\epsilon},\qquad
                w=\max(|u|,\sqrt{|v|})\le c .
       \quad}                                                        \tag{1}
$$
这里 $u,v$ 为实数。特别在齐次平移表下，[无迹与一般偶模板的热力学压强](bulk.md#合并补偿)有
$$
 \begin{aligned}
    p(u,v)
       &=p(0,0)+\tfrac12\chi_F u^2+\tfrac16 c_F u^3
                                  + c_{FG}uv+O(w^{3+\epsilon}),\\
    \chi_F&=\sum_x E[F_0 F_x],\qquad
    c_F=\sum_{x,y} E[F_0F_x F_y],\qquad
    c_{FG}=\sum_x E[F_0 G_x].
 \end{aligned}
$$
未中心化时另加两项一次矩。这一幂次估计不要求邻近的热力学函数处处可微。

## 任意多格

取[分色重抽 (1)](update.md)的 $a>0$，可先减小至 $a<1/2$。令 $0<\eta<a/10$，$m$ 是不超过 $w^{-1+\eta}$ 的最大二幂。$w=0$ 时结论显然。把模板置于边长 $m$ 的格上，参数变为
$$
                 z=m u,\qquad v'=m^2 v,\qquad \lambda=m w\le w^\eta.
$$
当 $N\ge m$，所用格数至多 $C(N/m)^3$，(1) 左端不超过
$$
   C N^3 m^{-3}\left(m^{-a}\lambda+\lambda^5\right)
       \le C N^3 w^3
                     \left(w^{a-(2+a)\eta}+w^{2\eta}\right).
$$
第一步取固定次数四。$c(S)$ 正好是 (1) 中扣除的三项。

## 不满一格

当 $N<m$，取 $l$ 为大于等于 $N$ 的最小二幂，补零后可在边长 $l$ 的立方上使用[复参数零点间隙](disk.md)。令 $t$ 为一维复参数，取
$$
       S(t)= t\frac{u}{w}\frac{D}{l}
                      +t^2\frac{v}{w^2}\frac{P}{l^2}.
$$
小圆盘内的原点分支 $\log E e^{S(t)}-c(S(t))$ 模有固定上界，见[小盘估计 (7)](thermal.md#从小圆盘得到真正的条件界)。前三阶系数及常数项恰为零，四阶系数由[固定阶的幂次估计](thermal.md#固定阶的贡献)为 $O(l^{-\delta})$，可取 $0<\delta<1$。这里按 $t$ 的权次合并，总阶低于四而权次为四的项亦含在内。
故在 $t=lw$ 处，余项至多
$$
           C [l^{-\delta}(l w)^4+(l w)^5]
              \le C' N^3 w^3( w^\delta+w^{2\eta} ).
$$
两种情形合并即得 (1)。齐次表时各系数由[绝对可和性](bulk.md#合并补偿)除以体积后收敛，热力学极限中有限范围边缘项的压强代价消失。
