# 在真实半径表上平均圆周磁响应

研究推导，待复核。有限图，活动平面记 $X+\mathrm i Y=r e^{\mathrm i\theta}$，余块正交，记 $a_i=r_i^2$。允许逐点独立的半径先验，密度相对 $\operatorname{Beta}(1,(N-2)/2)$ 一致可比，$N\ge3$。指数为
$$
       \sum_{ij} [J_{ij} r_i r_j\cos(\theta_i-\theta_j)
                    +K_{ij} Q_i\cdot Q_j]+\sum h_i X_i ,
$$
其中 $Q$ 含余下实际长度，全部系数非负。在 $i,j$ 两处要求场和两块的入射强度总和至多 $B$。置 $T_{ij}=X_i X_j+Y_iY_j$，$B_{ij}=X_iX_j-Y_iY_j$，$f$ 为非负窗，$X_f=\sum_l f_l X_l$。以 $\mathcal R$ 表示全部半径，定义
$$
           C^\circ(F)= E\operatorname{Cov}(X_f,F\mid\mathcal R).
$$
这一项只读给定表后的响应，外面的平均仍在原场。则
$$
 \boxed{\qquad
       0\le J_{ij} C^\circ(T_{ij})\le J_{ij} C^\circ(B_{ij})
                    \le C_B\big(C^\circ(B_{ii})+C^\circ(B_{jj})\big) .
       \qquad}                                                      \tag{1}
$$
常数还可读 $N$ 和先验比较常数。对 $J_{ij}$ 和半径均不要求正下界。

给定表后把[两枚同号荷 (1)](sine.md)用在强度 $J_{ij} r_i r_j$，场方向为 $(f_l r_l)$。乘回 $J_{ij} r_i r_j$ 后，最后一项只须控制两端单位角的响应。若该强度为零，左两项直接为零。因而只需
$$
                   C^\circ(\cos 2\theta_i)\le C_B C^\circ(B_{ii}).
$$
在其余位置的半径固定时，把条件活动角配分记为 $Z(r_i)$。用[同一平方 (2)](sine.md#双角的单项比较)，$Z(r_i)^2$ 乘单位角的条件协方差关于 $r_i$ 有非负幂级数。场方向在 $i$ 的外腿也只多一枚非负幂。又 $Z(r_i)$ 与 $Z(0)$ 一致可比，$\mathcal L(a_i\mid (a_l)_{l\ne i})$ 与本点先验一致可比。故在 $a_i\ge1/2$ 的一半区间已能收取整个积分的固定比例，得证。对入射边求和时若度数有界，常数再乘度数即可。

## 尚余何项

若 $N=3,4$，记 $g=E[X_f\mid\mathcal R]$，$U_{ij}=E[B_{ij}\mid\mathcal R]$。它们都是表上非降函数，由[两角序](../anisotropy/replica.md)及圆周 Ginibre。于是
$$
    C^\circ(B_{ii})\le \operatorname{Cov}(X_f,B_{ii})=:D_i,\qquad
      \operatorname{Cov}(X_f,B_{ij})
                    =C^\circ(B_{ij})+\operatorname{Cov}(g,U_{ij}).
$$
所以各向同性原图上，两场真边同号荷的无截断比较只需再估
$$
                 J_{ij}\operatorname{Cov}(g,U_{ij})
                                \le C_B(D_i+D_j).                    \tag{2}
$$
原图横轴等价，故这也足以得到逐色绝对响应的同阶上界，此处使用 $X$ 键导数非负及 $Y$ 键导数非正。三分量已有[换分块](mono.md)，四分量不能略去 (2)。
