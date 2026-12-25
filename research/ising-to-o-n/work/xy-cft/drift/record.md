# 每个前缀的平方泡图与普通增长纪录

**研究推导，待复核。** 在[真二荷严格幂降](power.md)的三维最近邻自由 XY、零场 $\beta_\chi$ 上，令
$$
  a_R=X_R/R^3,\quad g_r=G(re_1),\quad b_r=\sqrt{K(re_1)},\quad
  H_R=\max_{1\le r\le R} X_r/r^{3/2},\quad
  \mathcal B_R=\sum_{x\in Q_R} G(x)^2 .
$$
缩小常数 $\delta\in(0,1/4)$，固定某个 $3/2<\rho<3$，同一证明已给出
$$
   \max_{1\le l\le r}(l/r)^\rho b_l\le C r^{-\delta} a_r .
                                                                         \tag{1}
$$
二进读数向全部整数的转换只用轴值递减及盒平均的固定倍率比较。

## 全部前缀

存在 $\epsilon>0$ 使对每个 $R\ge2$
$$
      \boxed{\quad
       H_R\gtrsim R^\epsilon,\qquad
       \mathcal B_R\gtrsim R^{2\epsilon}.\quad}                       \tag{2}
$$
此外有 $c>0$，在每个 $[R^c,R]$ 上均可取一枚 $r$，使
$$
              X_l/X_r\le (l/r)^{3/2+\epsilon/2}
                              \qquad(1\le l\le r).
                                                                         \tag{3}
$$
可在 (3) 的任意此类尺度沿子列取磁场极限。这时原格二点在局部强 $L^2$ 收敛，平方质量在小尺度一致消失。

事实上对 $l\le R/8$ 用[折叠首次停止 (2)](../../large-charge/foldcharge.md#有限尺度式)及[反射下界 (3)](../../os/reflection.md#易感率和平方泡图)，得
$$
   1\lesssim H_R^4(l/R)^{1/2}
           +H_R^3 R^{3/2}(R/l)^{1/2} b_l
     \lesssim H_R^4\big((l/R)^{1/2}+(R/l)^2 l^{-\delta}\big).
$$
这里 $a_l\le H_R l^{-3/2}$。取 $l=\lfloor R^{1-\delta/4}\rfloor$，括号至多 $C R^{-\delta/8}$，可取 $\epsilon=\delta/32$。Cauchy 给 $\mathcal B_R\gtrsim H_R^2$。在 $l\le R$ 上最大化 $X_l/l^{3/2+\epsilon/2}$ 得 (3)，最大值至少为 $c'R^{\epsilon/2}$，由 $X_l\lesssim l^2$ 可取任意 $0<c<\epsilon/(1-\epsilon)$。这些格距的分片二点受局部上界 $C(|x|+1/r)^{-3/2+\epsilon/2}$ 控制，按[分离点核](../../ward/flux/chart.md)和支配收敛得平方收敛。

## 在所有超一次增长的纪录上

固定 $0<\eta\le1$，$C_0<\infty$。若一个半径 $R$ 满足
$$
           X_l/X_R\le C_0(l/R)^{1+\eta}
                               \qquad(1\le l\le R),
$$
则有
$$
     \boxed{\quad X_R\gtrsim_{\eta,C_0}
            R^{3/2+\delta\eta/2}.\quad}                             \tag{4}
$$
为证此式，按[折叠首次停止](../../large-charge/foldcharge.md#普通有向流与停止点)取 $0$ 到 $w=3Re_1$ 的普通开迹。因所给历史条件，在 $R$ 的任意固定正倍率 $g\asymp a_R$。在 $1\le d\le 4R$ 上 $g_d\lesssim a_R(R/d)^{2-\eta}$。以下常数可依赖 $C_0,\eta$。

对每个致停面，深度为 $d\le h\le R/4$ 的浅层贡献由[反射差分](../../large-charge/foldcharge.md#浅层用差分)至多
$$
 C R a_R^2\sum_{d\le h}(d+1)g_{2d}
                  \lesssim R^3 a_R^3(h/R)^\eta .
$$
对 $d>h$，按[深层的访问界](../../large-charge/foldcharge.md#深层用荷二)保留
$$
            4\sum_{y\in Q_R:\,d(y)>h} g_{2d(y)}
                                     \langle z_0 z_w\bar z_y^2\rangle .
$$
此处无需删除轴旁的细条。令 $s=1\vee|y|_\infty$。用[多标记的一访上界 (1)](../../embedding/association/residence-power.md#结论)和 (1)，
$$
                 \langle z_0 z_w\bar z_y^2\rangle
                                \le C a_R s^{-\delta} a_s .
$$
当 $s\le R/2$，$d(y)\ge R/2$，按 $s$ 二进分壳，故这部分至多 $C a_R^2\sum_{s\le R}^{\rm dyad}s^{-\delta} X_s\lesssim R^{3-\delta}a_R^3$。当 $s>R/2$，每层有 $O(R^2)$ 项，故总共至多
$$
    C R^{2-\delta}a_R^2\sum_{d>h}^{2R}g_{2d}
           \lesssim R^{3-\delta} a_R^3(R/h)^{1-\eta}
                                   \quad(0<\eta<1).
$$
取 $h=\lfloor R^{1-\delta}\rfloor$，两段加总上界 $C R^{3-\delta\eta}a_R^3$。因为必须停下，总质量为 $g_{3R}\asymp a_R$，所以 $R^3 a_R^2\gtrsim R^{\delta\eta}$，即 (4)。若 $\eta=1$，假设直接给 $X_R\ge c R^2$，也满足 (4)。

固定任何 $1<\gamma\le 3/2$，则 $X_R/R^\gamma$ 刷新过去最大值的每个大半径都满足 (4)，取 $\eta=\gamma-1$。在没有历史条件的单个半径上，(2) 只控制先前的某个半径，尚未得出 $\liminf\log_R X_R>3/2$。
