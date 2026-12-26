# 含独立高斯分量时从一阶响应移到无噪读数

**有限维推导，待复核。** 设 $T$ 是任意终端，$W$ 是已有资料。取
$$
        X=A+\sigma G\in\mathbb R^k,\qquad
        Y=\sqrt\lambda X+\xi ,
$$
$G,\xi$ 独立标准高斯，独立于 $(A,W,T)$，$\sigma>0$。不要求 $A$ 有任何先验矩。置
$$
     Z=\sqrt\lambda X-Y=-\xi,\qquad
     J=E|E[Z\mid T,W,Y]-E[Z\mid W,Y]|^2 .
$$
写 $p_T(z)$、$p(z)$ 为 $Z$ 给定 $(T,W,Y)$ 或 $(W,Y)$ 后相对标准高斯 $\gamma$ 的密度。

对每个 $0<\alpha<1$、$q>2$，只要 $\lambda\sigma^2\ge C_{k,\alpha,q}$，就有
$$
 \boxed{\qquad
    E\|p_T-p\|_{L^q(\gamma)}^2\le C_{k,\alpha,q}\,J^\alpha .
 \qquad}                                                           \tag{1}
$$
给定 $Y$ 后再给 $Z$ 等价于给原始 $X$。这里没有独立于已读资料的第二次测量。对任意固定 $a\ge1$，进一步提高 $\lambda\sigma^2$ 的固定下限即可使
$$
              E\int(p_T^a+p_T^{-a}+p^a+p^{-a})d\gamma\le C_{a,k}.   \tag{2}
$$

## 位移比

暂时固定 $W$。以 $f_T,f$ 表 $Y$ 在另给或不给 $T$ 时对 Lebesgue 测度的密度。这两种密度都严格正，梯度的对数形式分别为 $E[Z\mid T,W,Y]$ 及 $E[Z\mid W,Y]$。写 $d_T=\nabla\log(f_T/f)$、$L_T(y,h)=f_T(y+h)/f_T(y)$，同样定义 $L$。因似然的位移恒等式，
$$
     L_T(Y,h)=E[e^{h\cdot Z-|h|^2/2}\mid T,W,Y].
$$
所以对每个实数 $a$，$E L_T(Y,h)^a$、$E L(Y,h)^a$ 至多为 $\exp(C_a |h|^2)$，由 Jensen 和标准高斯公式即可。

对 $0\le t\le1$ 的 $f_T(y+th)f(y+h)/(f_T(y)f(y+th))$ 微分得到
$$
 L_T(y,h)-L(y,h)=
       \int_0^1 L_T(y,th)L(y+th,(1-t)h)\ h\cdot d_T(y+th)\,dt .
$$
平方后用 Jensen，将 $y$ 换为 $y+th$。按真实新 $y$ 分布，两个 $L_T$ 因子连同密度改换变成 $L_T(y,-th)^{-1}$。故对于任意 $\eta<1$ 接近一，
$$
          E|L_T(Y,h)-L(Y,h)|^2\le C_\eta e^{C_\eta |h|^2}J^\eta.   \tag{3}
$$
这里及 (1) 右侧 $J$ 为定义的响应平方均值。具体把 $|d_T|^2$ 拆出 $|d_T|^{2\eta}$ 按原二阶矩计，其余因素用固定高阶 Hölder。$d_T$ 本身有全部固定阶矩，因为它是两份标准高斯条件均值之差。最后对 $W$ 用凹性。

## 从实位移回到密度

记 $\rho=(1+\lambda\sigma^2)^{-1/2}$，$U=(Y-\sqrt\lambda A)\rho$。给定 $(A,T,W)$，$U$ 是标准高斯，$Z$ 与 $U$ 为相关系数 $-\rho$ 的联合高斯。故在这些资料及 $Y$ 给定后，$Z$ 为均值 $-\rho U$、协方差 $(1-\rho^2)I$ 的高斯。将这一高斯相对标准高斯的密度取 $a,-a$ 次积分，若 $\rho\le c_a$ 充分小，至多为 $C_{a,k}\exp(C_a\rho^2|U|^2)$。混合时用 Jensen 并对 $U$ 取平均，得到 (2)。

以归一多元 Hermite 基 $H_\nu$ 展开 $p_T-p=\sum b_\nu H_\nu$。由 Mehler 公式及条件 Jensen，
$$
      b_\nu=(-\rho)^{|\nu|}\{E[H_\nu(U)\mid T,W,Y]
                                    -E[H_\nu(U)\mid W,Y]\},
        \qquad E|b_\nu|^2\le4\rho^{2|\nu|}.
$$
因此有实位移级数
$$
          L_T(Y,h)-L(Y,h)=\sum_\nu b_\nu\,h^\nu/\sqrt{\nu!}.         \tag{4}
$$
对固定 $h$ 由高斯指数的二阶展开得到。下文亦可对 $(T,W,Y,h)$ 在二阶积分，绝对求和由上述系数界给出。

取 $h=\delta V$，$V$ 为独立标准高斯，$0<\delta\le1$ 足够小使 (3) 可积。截取 (4) 右侧到总次数 $n$，记为 $P_n$。因 $\|V^\nu/\sqrt{\nu!}\|_2\le 2^{|\nu|/2}$，有
$$
           \|P_n\|_2\le C_\eta J^{\eta/2}+C_k(C_k\rho)^{n+1}.
$$
在有限次多项式空间还满足
$$
      \left(\sum_{|\nu|\le n}E|b_\nu|^2\right)^{1/2}
                         \le C_k (C_k/\delta)^n \|P_n\|_2 .
$$
确实把 $P_n$ 在 $V$ 的 Hermite 基中展开，单变量归一基 $H_j$ 写成 $V^{j-2l}/\sqrt{(j-2l)!}$ 时系数模为 $\sqrt{j!/(j-2l)!}/(2^l l!)\le 2^{j/2}$，最后一步平方并用两个二项式系数。取张量积再求和仅多付固定维数下指数代价。最后除掉 $\delta^{|\nu|}$ 即得。

对输出在 $z$ 上用高斯超收缩，低次项至多再付 $(q-1)^{n/2}$，余项按每阶的系数界直接求和。于是
$$
       (E\|p_T-p\|_q^2)^{1/2}
              \le C\{C_*^n J^{\eta/2}+(C_*\rho)^{n+1}\}.
$$
先取 $\alpha<\eta<1$，再取 $\delta$，于是 $C_*$ 固定。对 $0<J<1$ 取 $n=\lfloor c\log(1/J)\rfloor$，$c>0$ 足够小，再把 $\rho$ 的上限取小，得到 (1)。$J=0$ 时令 $n\to\infty$，$J\ge1$ 时用 (2)。

作为一项直接推论，在 $Y,W$ 已知后补给真实 $X$ 的平均条件 $\chi^2$ 信息至多为 $C J^\alpha$，只要在 (1) 先取稍大指数、大于二的 $q$，再用 (2)、Hölder。从有限精度提升到无穷精度所用的独立高斯分量是实质条件。
