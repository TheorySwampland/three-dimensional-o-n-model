# 两份路径换尾后的逐样本输运界

[改变中间记录](replace.md)已经给出单侧每一格的平均下界。这里同时在两个位置使用变动，得到更大的常数、任意耦合下的指数矩，以及只用一路径上的能量标签就有的逐样本比较。

## 一　交换两段尾部

按[真实端向量](band.md)取
$$
  T=T_{\rm 原}/\|T_{\rm 原}\|,\qquad
  a_i=T^{L-i}b/\sqrt{Z_{2L}},\quad d_i=T^{L+i}b/\sqrt{Z_{2L}},
  \quad p_i=a_i d_i,\quad
  \psi=a_0=d_0,\quad v_i=\frac1{2i}\log(a_i/d_i).
$$
以下 $i\ge1$，中心处 $v_0$ 另按一步自耦合定义，$p_0v_0=V_0$。仍记 $R_i=p_i v_i$，$H_i=R_i-V_0$。设 $1\le i<j\le L$，$k=j-i$，$\theta\in[0,1]$。在两份原柱样本 $s,s'$ 上，令 $X_l=X_l(s),\ X'_l=X_l(s')$。置
$$
 \begin{aligned}
    w_k&=\frac1k\log(\psi/d_k),\\
    P(s)&=k w_k(X_0)+(i-1+\theta)v_i(X_i),\\
    Q(s')&=(j-1+\theta)v_{j-1}(X'_{j-1}).
 \end{aligned}
$$
这里 $P,Q$ 为实数读数。给第 $i,j$ 两条边取相同朝向的同一正分解
$T=A B^*$，记录如[前文](replace.md#一令一条边上的中间记录具有指定的边缘)，由近到远依次是核 $A,B$。以下使用紧空间严格正核或正文的高斯核。记 $Z_i$ 为第一份样本上第 $i$ 条边的记录，$Z'_j$ 为第二份样本上第 $j$ 条边的记录。

**命题。** 在中间记录空间上有可测正函数 $f$ 满足
$$
   \boxed{\qquad
      \mathbb E [e^{-P(s)}/f(Z_i)]\le1,\qquad
      \mathbb E [e^{Q(s')} f(Z'_j)]\le1 .
   \qquad}                                                          \tag{1}
$$
每份期望只用一根原柱。

**证明。** 对实层函数 $u$，$A^*u,B^*u$ 表示按实层先验积分。设
$$
  r=e^{(1-\theta)v_i}\sqrt{p_i},\qquad
  t=e^{\theta v_{j-1}}\sqrt{p_{j-1}},\qquad
  F=A^*d_{j-1},\qquad G=B^*a_j .
$$
给第一份样本加权 $e^{-P(s)}$ 后，$Z_i$ 的未归一密度为 $F B^* r$。事实上中心的乘子把从左到达中心的 $\psi$ 换成 $d_k$，再向右到 $i-1$ 即 $d_{j-1}$；另一端的乘子将 $a_i$ 换成 $r$。第二份样本加权 $e^{Q(s')}$ 后，$Z'_j$ 的未归一密度为 $(A^*t)G$。两份密度的乘积重新配对，得到
$$
         \int FG\,d\tau=1,\qquad
         \int (A^*t)(B^*r)d\tau=\langle t,T r\rangle\le1 .
$$
第一式是短路补上中心的 $k$ 步后恰好恢复原长度。第二式由[实层端面收缩](ladder.md#一反向落差的指数矩)，
$\|T^\theta t\|\le1,\ \|T^{1-\theta}r\|\le1$。因此取
$$
              f=\left(\frac{F B^*r}{(A^*t)G}\right)^{1/2}
$$
时，(1) 的两份期望相等，且由 Cauchy 至多为一。特别在 $j=i+1,\ \theta=1/2,\ A=B$ 时，$r=t$，只用
$$
                 f=\left(\frac{A^*d_i}{A^*a_{i+1}}\right)^{1/2}.    \tag{2}
$$

## 二　任意耦合与亲合度

允许先从各自的实层对中产生部分记录 $W,W'$，再用**同一个**核 $K$ 得到 $Z_i,Z'_j$。每边要求原样本加上部分记录为指定的联合律，两边允许任意耦合。记
$$
        \mathcal B(w,w')=\int\sqrt{K(w,dz)K(w',dz)}
$$
为 Hellinger 亲合度，平方根用任何共同支配测度定义。则
$$
 \boxed{\qquad
    \mathbb E\left[e^{(Q(s')-P(s))/2}\mathcal B(W,W')\right]\le1 .
 \qquad}                                                            \tag{3}
$$
事实上 $\mathcal B(w,w')\le\sqrt{K(1/f)(w)K f(w')}$。对两份样本的耦合再用一次 Cauchy，以 (1) 控制两个因子即得。

在球面模型中令
$$
 \begin{aligned}
    W &=\sqrt\beta(C X_{i-1}+C^{-\mathsf T}X_i)+\sqrt v\,G_1,\\
    W'&=\sqrt\beta(C X'_{j-1}+C^{-\mathsf T}X'_j)+\sqrt v\,G_2 ,
 \end{aligned}
$$
其中 $C$ 为任意实可逆矩阵，$0\le v<1$，高斯各自为独立于本柱的标准高斯，允许两边相依。按[高斯正分解](latent.md#二高斯分解和平方输运)，$K$ 可以取方差 $1-v$ 的加噪通道。其亲合度是 $\exp(-|w-w'|^2/[8(1-v)])$，故
$$
 \boxed{\quad
    \mathbb E\exp\left\{\frac{Q(s')-P(s)}2
                         -\frac{|W-W'|^2}{8(1-v)}\right\}\le1 .
 \quad}                                                             \tag{4}
$$
特别地
$$
   \Pr\left\{\frac{|W-W'|^2}{4(1-v)}
                        < Q(s')-P(s)-2u\right\}\le e^{-u},\qquad u>0 .
                                                                    \tag{5}
$$
对给定有限组比较，可对例外概率求和。只用期望时没有对数余项。事实上 (4) 的 Jensen 不等式与 $p_0 w_k\le V_0$ 给出
$$
 \boxed{\quad
  \frac{W_2^2(\omega_{i,v},\omega_{j,v})}{4(1-v)}
     \ge (j-1+\theta)R_{j-1}-(i-1+\theta)R_i-k V_0
     \ge k H_{j-1}.
 \quad}                                                             \tag{6}
$$
$\omega$ 是相应的边缘律，任意边缘耦合都可以按给定部分记录后的条件律补齐原样本。中心上界用[自耦合检验](../center-time/reverse.md#同一对路径的两个相对熵)，末式用 $R_{j-1}\ge R_i$。

## 三　平均值保留完整的配平差

还可以优化 (1) 中两个乘子。保持 $k w_k$ 不变，令实层正密度 $t,r$ 使
$$
                    t(x)T(x,y)r(y)d\sigma(x)d\sigma(y)
$$
是 $p_{j-1},p_i$ 的最优耦合。现在取
$$
  P(s)=k w_k(X_0)+\log(a_i/r)(X_i),\qquad
  Q(s')=\log(t/d_{j-1})(X'_{j-1}).
$$
第一节的证明不变，$\langle t,T r\rangle=1$。按[半步变分](directed.md#一半步及其两种自耦合)同样的归一化，取 $C_T(p,q)$ 如[前文 (1)](replace.md#一令一条边上的中间记录具有指定的边缘)，有
$$
  p_{j-1}\log(t/\sqrt{p_{j-1}})+p_i\log(r/\sqrt{p_i})
                         =C_T(p_{j-1},p_i).
$$
所以 (4) 再给
$$
 \boxed{\quad
   \frac{ W_2^2(\omega_{i,v},\omega_{j,v})}{4(1-v)}
       \ge (j-1)R_{j-1}-iR_i+C_T(p_i,p_{j-1})-k p_0 w_k .
 \quad}                                                             \tag{7}
$$
第一项减第二项正是从第 $i+1$ 步至第 $j-1$ 步的实际代价和。因此 (7) 将[单个中间记录的下界 (4)](replace.md#二高斯记录的平方输运)的系数二提高到四。尤其一格时有
$$
   W_2^2(\omega_{i,v},\omega_{i+1,v})
                        \ge4(1-v)(V_i-p_0 w_1)
                        \ge4(1-v)(V_i-V_0).
$$
这里按真实两端最优耦合选择端乘子；若要给同一批样本上的不同层距使用共同读数，第一节的 $v_i$ 更直接。

## 四　一格位移只匹配一个整数

取 $j=i+1,\ \theta=1/2$，给每一份样本同样的整数标签
$$
                 J_i=\lfloor i v_i(X_i)\rfloor .
$$
假设耦合只要求两边 $J_i$ 相同，允许 $X_i\ne X'_i$。则由 (5) 得
$$
    \Pr\left\{\frac{|W-W'|^2}{4(1-v)}
                   < v_i(X_i)-w_1(X_0)-2-2u\right\}\le e^{-u}.        \tag{8}
$$
因为 $(i+1/2)|v_i(X_i)-v_i(X'_i)|\le 1+1/(2i)$。由[共同中心上界](flux.md#二一个共同的中心上界)，$w_1(X_0)\le v_0(X_0)+B$，$\Pr(B>u)\le C e^{-u/2}$。

例如在[各方向落差](ray.md)的立方体异常假设下，有同一批概率下极限为正的样本 $\mathcal A_L$，在所列每个方向和所有 $i\ge J_L$ 同时有
$v_i(X_i)-v_0(X_0)\ge(2-o(1))\log i$，$\log J_L=o(\log L)$。对这些方向的每个给定 $i<L$，若两边只匹配本方向的 $J_i$，在第一份样本属于 $\mathcal A_L$ 时，除去概率 $o(1)$ 的例外，便有
$$
                 |W-W'|^2\ge (8-o(1))(1-v)\log i .
$$
只须令 $u=\sqrt{\log J_L}$。若给同一份样本配以每个位置各自的样本及噪声，分别要求相应的整数相同，则在任意给定的确定性区间 $[a,b]\subset[J_L,L-1]$ 上，(8) 的平均例外比例至多为 $e^{-u}$，故结论可在该区间除 $o(b-a+1)$ 个位置外同时成立，损失概率仍趋零。这里没有对所有位置的最大例外作同样断言。

这个整数也可用于[给定辅助记录的上界](anchor.md#一给定任意辅助记录的配平差)。对 $2\le i<L$ 有
$$
 \begin{aligned}
 H(J_i\mid X_{i-1})&\le C+\log(1+\Delta_i),\\
 H(J_i\mid X_{i+1})&\le C+\log(1+\Delta_{i+1}).
 \end{aligned}                                                       \tag{9}
$$
$H(\cdot\mid\cdot)$ 是离散条件熵。事实上按[同侧反向落差 (2)](ladder.md#一反向落差的指数矩)，
$$
   i\mathbb E|v_i(X_i)-v_{i-1}(X_{i-1})|
                    \le i(R_i-R_{i-1})+2=\Delta_i+2 ,
$$
对 $i+1$ 同样处理。因此预测整数 $\lfloor i v_{i-1}(X_{i-1})\rfloor$ 的误差绝对值均值至多为 $\Delta_i+3$。一个整数若绝对值均值至多为 $d$，其熵至多 $C+\log(1+d)$，只须用正比于 $\exp(-|n|/(1+d))$ 的参考概率作熵上界。另一侧同理。任何相应的中间记录也有 (9) 的上界，因为它把两个实层隔开。

由此，给定能量整数时的实层相邻配平差及对称高斯中间层相邻配平差，按标签平均至多增加
$C+\log(1+\Delta_i)+\log(1+\Delta_{i+1})$。在 $i\ge L^a$、$a>0$ 固定，且具有[小相对增量](alternate.md#三一个对所有分解都适用的判据)的层距上，若有中心异常，则 $H_i\ge c_a\log L$，故所增加的量是 $o(H_i)$。这些估计尚未从配平差控制 (8) 左端之距离。
