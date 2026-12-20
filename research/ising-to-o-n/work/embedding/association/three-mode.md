# 四荷小量把二荷的比值压到三分之一

仍取[单臂的第二根腿](motion.md)的三维铁磁 XY 模型及假设
$$
                  \kappa>0,\qquad k_\alpha=0,\qquad k_\delta=1.
$$
写 $K_m(x)=c(m\delta_0-m\delta_x)$，$K=K_2$，$G=K_1$，$B_R=\sum_{Q_R}G^2$。则对任意 $\epsilon>0$ 有
$$
 \boxed{\quad
  \frac{K(x)}{G(x)^2}
       \le\frac{\kappa^2}3+\epsilon
                 +C_\epsilon \left(\frac{K_4(x)}{G(x)^4}\right)^{1/3}
                        \qquad(|x|\text{ 充分大}) .
 \quad}                                                                    \tag{1}
$$
相应的全盒平均满足
$$
 \boxed{\quad
    \sum_{x\in Q_R}\left(K(x)-\tfrac{\kappa^2}3 G(x)^2\right)_+
                     =o(B_R),\qquad
    \limsup_{R\to\infty}\frac{\sum_{Q_R}K}{B_R}\le\frac{\kappa^2}3 .
 \quad}                                                                    \tag{2}
$$
第一式中的 $1/3$ 源于四阶系数消失时，单向源多项式在归一化后至多留三个正的倒零点。得到 $\kappa^2$ 还需要两组各自分散的测试，直接用单个格点没有这一因子。

## 一条单向源的四阶系数

对任意有限支撑、非负实系数的 $S=\sum f_i z_i,\ T=\sum g_j z_j$，记 $C_m=\pi(S^m\bar T^m)$，$\pi$ 为零场自由态。假设 $C_1>0$，则
$$
               \frac{C_2}{4C_1^2}
                      \le \frac13+\frac13
                           \left(\frac{C_4}{24 C_1^4}\right)^{1/3}.
                                                                            \tag{3}
$$
事实上，整函数
$$
       \pi\exp(S+t\bar T/C_1)
            =\sum_{m\ge0}\frac{C_m}{(m!)^2 C_1^m} t^m
$$
是常数项一、其余系数非负且只含负实零点的多项式的局部一致极限。有限图上用[荷变量稳定截断](../../lee/response.md#单点谱表示)，令两组源为 $\sqrt t f,\sqrt t g/C_1$，指数约定若有 $1/2$ 则均再乘二。由平衡性得到关于 $t$ 的多项式。$t$ 不在非正实轴上时取实部为正的平方根，故先对严格正的源成立，再用连续性与 Hurwitz 处理零分量。可将各截断先除以常数项，再按系数为一的要求调整一次项。有限支撑测试有界，在大自由盒极限中也有复紧集一致收敛。

对每个归一化多项式写为 $\prod_l(1+p_l t)$，$p_l>0$ 递减排列，$\sum p_l=1$，可补零。放 $r=\sum_{l\ge4}p_l$。按 $(p_l)$ 独立抽四次，每一步在先前至多三项以外的概率至少为 $r$，故四项互异的概率 $24e_4(p)\ge r^3$。而
$$
             e_2(p)=\tfrac12(1-\textstyle\sum p_l^2)
                 \le \tfrac12(1-(1-r)^2/3)\le(1+r)/3 .
$$
取极限给 (3)。

## 两端各取若干固定点

给定 $\eta>0$，存在有限支撑的概率权 $f$ 使
$$
           B(f):=\sum_{i,j}f_i f_j b_{i+j} \ \ge\ 2/\kappa-\eta .
                                                                            \tag{4}
$$
取充分大的固定整数 $m$，依次选 $m$ 个点，每次新点 $x$ 对已选的每个 $i$ 都要求 $b_{i+x}\ge 2/\kappa-\eta/2$。这是可行的，因为[二荷系数的饱和 (2)](motion.md#移动第二根腿与二荷系数的饱和)对每个固定平移也成立。具体地，$G(x-i)\ge G(i)G(x)$，而 $X_{R+|i|}\le C_i X_R$，所以有限多个坏集的 $G$ 加权比例趋零。取均匀权，对角项只占 $1/m$，即得 (4)。

取 $S$ 的系数为 $f$，$T$ 的系数为 $f$ 平移 $x$ 后所得。由[固定平移比](../../xy-threshold/separation.md#二点的固定平移和好壳)及[二荷秩一](rank-two.md#结论)，有
$$
          C_1=(1+o_f(1))G(x),\qquad
          C_2=B(f)^2 K(x)+o_f(G(x)^2).
$$
另有 $C_4\le C_f K_4(x)$。把 $4\delta_0-4\delta_x$ 的各枚单位荷移至所选的固定位置即可，每项只需有限条固定长度路径的降阶乘，归一化后由[固定荷数下的重数界](../../switch/visit/mark.md#余荷固定时的边占用矩)控制。因此 (3) 给
$$
        \frac{K(x)}{G(x)^2}
          \le\frac4{3 B(f)^2}+o_f(1)
                    +C'_f \left(\frac{K_4(x)}{G(x)^4}\right)^{1/3}.
$$
由 (4) 先固定足够小的 $\eta$，再取足够远的 $x$，给出 (1)。

最后用[四荷平均 (8)](four-charge.md#四荷二点的加权平均)，
$$
     \sum_{Q_R} G(x)^2\left(\frac{K_4(x)}{G(x)^4}\right)^{1/3}
           \le B_R^{1/3}\left(\sum_{Q_R}\sqrt{K_4(x)}\right)^{2/3}
           =o(B_R).
$$
乘回 (1) 并求和，再令 $\epsilon\downarrow0$ 即为 (2)。这一结论未给 $(K/G^2)$ 在全部远点上的一致上界 $\kappa^2/3+o(1)$，因为没有在全部远点证明相对四荷消失。
