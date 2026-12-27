# 大次数的高密度可以传过任意固定次幂半径

研究推导，待复核。沿用[Walsh 替换](walsh.md)的两类读数、两种分量数和齐次普通键。令 $k$ 为充分大整数，记
$$
        \mathcal R(k)=
         \left\lfloor
          \exp\left(\epsilon(\log k)^2/\log\log k\right)
                               \right\rfloor .
$$
固定 $\epsilon>0$ 充分小。取任意整数 $k^{1/8}\le L\le\mathcal R(k)$，要求 $Q_{L+1}$ 可嵌入周期。写 $b_o$ 为触及 $o$ 的**普通边**合计次数，不含场和测试。所有常数可依赖参数紧区间、总标签上界。

## 局部尾

对任意固定正整数 $a$，读数 I 或 II 中 $b_o\ge k$ 的部分除以 $Z^2$ 后至多为
$$
 \boxed{\qquad C e^{-c\sqrt k}d_o
                + C e^{-cL^3} + C_a (h L^3)^a ,
        \qquad h L^3\le1 .\qquad}                                   \tag{1}
$$
零场时直接取 $L=\mathcal R(k)$，此时对每个固定 $p>0$，绝对余项都是 $o(e^{-k^p})$。第二类中 $z$ 任意。若把本点场次数也计入 $b_o$，则对同一 $a$ 仍成立，先取 $k$ 大于 $2a$，下文起点改为 $n_1\ge k/2$ 即可。

先在 $Q_L$ 内部令场系数乘 $1/(hL^3)$，原积分中对应的真实作用变化至多为常数。零场无需这一步。用逐项正性，总场次数至少 $a$ 的部分除以 $Z^2$ 后至多是 $C(h L^3)^a$。给定 $z$ 或读数有界只改变常数。同样把触及 $Q_L$ 的全部普通边及内部场作用加倍，付 $\exp(C L^3)$，故它们的合计次数大于 $T=\lceil B L^3\rceil$ 的部分至多为 $C e^{-cL^3}$，$B$ 取固定大数。余下均在[局部替换 (1)](walsh.md#局部替换结论)的次数范围内，$M=C_0\log(2+T)\le C(\log k)^2$。

## 逐段传递

由 $r=1$ 先跳到 $R_1=\lfloor k^{1/8}/2\rfloor$。在局部替换中取 $l=\sqrt k$。若未落在所述例外部分，则
$$
    k/2\le n_1\le C M^C (n_{R_1}+R_1^3)/R_1
                                   + C M R_1^3+C\sqrt k .
$$
因此 $n_{R_1}/R_1^3\ge k^{7/10}$。若 $L<8R_1$，已经与总次数上界矛盾。否则从 $R_1$ 经若干步到 $L$，每步 $r\to R$ 要求
$$
       8\le R/r\le k^{1/32},\qquad
       \text{步数}\ \le C+ C\epsilon\,\log k/\log\log k .
$$
例如按实数等比后取整，可将最后一个过短步与前一个合并，预留一半对数步长。每步都有 $1/R\le(r/R)^3$。取 $l=r^3\sqrt k$，在局部替换余下部分得到
$$
     \frac{n_r}{r^3}
        \le C M^C\left(\frac{n_R}{R^3}+1\right)+C M k^{3/32}
                                      +C\sqrt k .
$$
只要前段密度至少 $k^{3/5}$，后段密度至少保留前段的 $(C M^C)^{-1}$ 倍。全部步长的对数损失至多
$O(\log\log k)+C\epsilon\log k$，所以可始终保有 $k^{3/5}$。到达 $L$ 矛盾。把各步例外权重相加只付 $C e^{-c\sqrt k}d_o$，证得 (1)。

## 一条活动键

对原有场有限周期、$F=X_x$，令 $A_e=\operatorname{Cov}(F,T_e)$。有
$$
 \boxed{\qquad
           0\le A_e\le C k d_o+C e^{-cL^3}
                                  + C_a(h L^3)^a .\qquad}           \tag{2}
$$
用[一条原边的条件导数](../loading/shell.md#一条原边的响应)，给定 $a_o=z$，$f(z)=E_z F$，则
$f'(z)\ge\gamma \operatorname{Cov}_z(F,T_e)/(2z)$。该条件协方差乘两份条件配分就是第二类读数的两倍。$b_o<k$ 的项在 $z$ 积分中多乘 $1-z$ 至多损 $C k$，这是 $b_o$ 包括本点场时的版本。单点阈值分解控制
$\int z(1-z) f'(z)\,\nu(dz)\le C d_o$，三分量见[相应的 Beta 先验](../loading/sign.md#两端的单点先验)。高次数直接用 (1)，全协方差的条件均值项用同一个阈值分解。多出的 $e^{-c\sqrt k} d_o$ 已经吸收在首项里。
