# 改变观测精度时四形式的局部原函数

**条件推导，待复核。** 取[极点四形式](flux.md#只余一个四面体)。给出它随观测精度变化的精确公式。只要在一段精度上仍可作真实匹配的局部替换，四形式在这段上只改变一个局部三形式的外微分，另有替换误差。为此不需要积分布朗创新的雅可比，也不需要在两个不同精度的报告之间直接比较密度比。下限降到何处由匹配预测尾决定。

## 只对一个坐标变精度

有 $n$ 个实报告
$$
                 Y_i=\sqrt{t_i} X_i+Z_i,\qquad 0<t_i\le1 ,
$$
$Z$ 独立标准高斯，$X$ 取两种可能的真场信号。把两份密度记为 $p,q$，置
$$
 \mu=(p+q)/2,\qquad \ell=(q-p)/(p+q),\qquad
              A_p=2\ell+\ell^2,\qquad A_q=\ell^2 .
$$
用 $\partial_i$ 表对报告数值 $y_i$ 的偏微分，$s_i=\partial_i\log\mu$。对 $R=p,q$ 有精确公式
$$
 \boxed{\quad
      t_i\partial_{t_i} A_R
            =-\tfrac12\Big[\partial_i^2 A_R+
                     (y_i+2s_i)\partial_i A_R
                           -2(\partial_i\ell)^2\Big]=:B_{R,i}.
       \quad}                                                       \tag{1}
$$
事实上 $\rho=p,q$ 均满足 $2t_i\partial_{t_i}\rho=-\partial_i(y_i\rho)-\partial_i^2\rho$，由高斯平移直接微分。$\mu,\ell\mu$ 满足同一式，相减得 $2t_i\partial_{t_i}\ell=-\partial_i^2\ell-(y_i+2s_i)\partial_i\ell$。两份 $A_R$ 对 $\ell$ 的二阶导数都为二，这给出 (1)。若只换一部分坐标的精度，$B_{R,i}$ 只对这些坐标求和。

这里 $s_i$ 是混合律的得分，**不**对混合律假设屏蔽。若 $s_i^p=\partial_i\log p$，$u_i=\partial_i\log(q/p)$，则
$$
                  s_i=s_i^p+\tfrac{1+\ell}2u_i .
$$
只用单场匹配即可，详见下面。

## 局部化

固定四面体 $I_*=(a,b,c,d)$，胞宽 $h$。在同一有限表上让各 $t_i=t$，记 $v=\log t$，从 $v=0$ 变到 $v_0<0$。假设各 $v$ 的资料允许[环上的乘积估计](../exit/ring.md)及其证明所用的[单点得分估计](../exit/turn.md#平滑所给的指数)。短盒 $B_i^0$ 的半径至多 $c h$，取 $c$ 足够小，使每个短盒至多接触四个不同的胞，且它若与 $a,b,c,d$ 均接触，必在第二图中心固定倍 $h$ 邻域内。这可用[重心帽函数](../exit/form.md#三维格胞的选取)保证。取
$$
             \Gamma_R=d_a d_b d_c d_d A_R,\qquad
             B_{R,i}^0=B_{R,i}\text{ 的短盒版本} .
$$
短盒版本在 (1) 的全部因子中同时改用同一短盒的边缘密度。下文 $P_*$ 表 $1+n+\epsilon^{-1}$ 的固定幂，$n$ 仍允许 $O(\epsilon^{-6})$。对任意至多四次的坐标偏导 $\partial^\alpha$，
$$
             \|\partial^\alpha(B_{R,i}-B_{R,i}^0)\|_{r_*}
                       \le C P_* D^{1.3},\qquad r_*>2 .            \tag{2}
$$
范数在各自真实律上，所需常数假定对这段 $v$ 一致。这一精度区间内的前提比[原比较](../exit/assemble.md)在精度一的要求强。

说明 (2)。对 $\partial_i A_R,\partial_i^2 A_R,\partial_i\ell$ 直接用[环估计 (3)](../exit/ring.md#分成内环外)。乘子 $y_i,s_i$ 及两种短盒版本的固定阶矩至多 $P_*$。对 $s_i-s_i^0$，记上标 $0$ 为短盒，$b$ 为[同一证明](../exit/ring.md#指定一枚导数)中更小的居中盒。先有
$$
             s_i=s_i^{p,b}+\tfrac{1+\ell}2u_i^b+r,\qquad
          \|r\|_{L^2(\mu)}\le C P_* D^7 ,
$$
这是在两份得分前分别乘 $(1\pm\ell)/2$，再用各自真实单场屏蔽。短盒版本用同一 $b$，$\ell$ 换成 $\ell^0$，误差在 $\mu$ 下也有同样界，因为短盒的 $\mu$ 边缘正是它的混合律。相减只须控制 $(\ell-\ell^0)u_i^b$，即为该文[远近乘积](../exit/ring.md#乘积二阶矩)，付 $P_*D^{1.85}$。由 Hölder 及任意固定高阶矩，(1) 的差在略高于二阶可保留 $D^{1.45}$。最后用[高阶差商](../exit/turn.md#混合导数的局部版本)对整个差作至多四次微分；未作差时所有固定阶导数都有固定高矩的多项式界，差商阶数取足够大的绝对常数，即得 (2)。

## 三形式

取下列只读第二图中心固定倍 $h$ 邻域的三形式，
$$
        \eta_{R,v}=\sum_{i:B_i^0\ \mathrm{遇到}\ a,b,c,d}
                                    d_b d_c d_d B_{R,i}^0 .
$$
由于每个所用短盒均只涉及四个胞，$d\eta_{R,v}$ 中只有 $d_a$ 可以再作用。其它短盒对四重混合导数给零。于是
$$
       \partial_v\Gamma_R=d\eta_{R,v}+\mathcal R_{R,v},
             \qquad \|\mathcal R_{R,v}\|_{r_*}\le C P_*D^{1.3}.       \tag{3}
$$
单个短盒随 $v$ 改变，不对它求 $v$ 导数。只需可测的选择，例如按有限个区间分段选定。另由同一短盒 Hellinger 距离控制的高阶导数界，对任意小 $\zeta>0$ 可取 $r>2$ 和 $1<u<1.05$ 使
$$
  \|\eta_{R,v}\|_r\le C D\epsilon^{-\zeta},\qquad
  \|\eta_{q,v}\|_u\le C D^{1.8}.                                   \tag{4}
$$
这里 $h$ 为足够小的 $\epsilon^{-1}$ 的固定正幂或其对数幂。每个短盒至多 $C h^3$ 个坐标，Hellinger 距离由[短盒界](../exit/globe.md#每个短盒的距离自动受控)及加噪收缩至多 $C D h^{C_a}$。$q$ 侧 (1) 的每一项都含至少两枚 $\ell$ 或其导数，故同[两个指数的估计](sphere.md#同一组势在两个指数下的估计)。局部四形式 $\omega_{I_*,v}$ 也有 (4)，且 $\Gamma_R-\omega_{I_*,v}$ 在 $r_*$ 阶至多 $C P_*D^{1.5}$，必要时稍降 $r_*$。
