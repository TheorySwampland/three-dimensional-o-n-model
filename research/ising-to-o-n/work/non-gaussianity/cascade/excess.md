# 在真空圈作泊松标记后每圈扣第一枚

**研究推导，待复核。** 用[小圈检验](tiny.md)的假设与记号，$N\ge3$，$\kappa=N/2$。给每枚真空圈独立放均值 $c\ell_\gamma$ 的 Poisson 标记，$c>0$。记标记数为 $n_\gamma$，置
$$
        K_c=\sum_\gamma n_\gamma,\qquad
        B_c=\sum_\gamma\mathbf1_{n_\gamma\ge1},\qquad
        E_c=K_c-B_c .
$$
$K_c$ 为均值 $c\sum_i v_i$ 的 Poisson 数，与真空表独立。也可在每个格点独立放均值 $cv_i$ 的标记，按该点实际时间份额投到各圈。格点上三项都有限。下文只取 $E_c$ 的尺度极限，不把头两项分开取极限。

## 两次矩

记 $N_u$ 为均值 $u$ 的 Poisson 数，$F(N)=(N-1)_+$。有
$$
 \boxed{\quad
    \lim_R\mathbb E E_c=\kappa\int\mathbb EF(N_{c\ell})\,d\mathcal L_*,
        \qquad
    \lim_R\operatorname{Var} E_c=
                  \kappa\int\mathbb EF(N_{c\ell})^2\,d\mathcal L_* .
        \quad}                                                       \tag{1}
$$
第二式内为平方的期望。确实
$$
     \mathbb EF(N_u)=u-1+e^{-u},\qquad
     \mathbb EF(N_u)^2=u^2-u+1-e^{-u}.
$$
两者都是 $O(u^2)$，除以 $u^2$ 后为有界连续函数。因此和[小圈方差 (1)](tiny.md#同一份总时间的两个读数)一样，可以用一枚和两枚互异真空圈的极限，异圈抵消均值平方。

用[参考特征值](spectrum.md#参考谱与单圈量) $\lambda_j$，在 $c\ge1$ 时有
$$
   \lim_R\mathbb E E_c
        =\kappa\sum_j [c\lambda_j-\log(1+c\lambda_j)]
          \asymp_v c^{3/2},\qquad
   \lim_R\operatorname{Var}E_c
        =c^2V-\lim_R\mathbb E E_c .
                                                                    \tag{2}
$$
确实正半轴上的参考裸圈按占用正值的像为 $\sum_j e^{-u/\lambda_j}du/u$。分别按 $c$ 微分再积分得到第一式。用 $x-\log(1+x)\asymp\min(x^2,x)$ 和 $\lambda_j\asymp_v j^{-2/3}$ 在 $j\asymp c^{3/2}$ 分开求和即可。第二式用单圈两次矩相加恰为 $u^2$。故此试验在牛顿平台要求方差与均值之比至少以 $\sqrt c$ 增长。尤其若有 $\operatorname{Var}E_c\le C\mathbb E E_c+o_R(1)$，且对任意大的一列 $c$ 用同一 $C$，便排除该分支。

## 格点上的分色压强

定义
$$
     P(p,c)=\mathbb E^\circ\prod_\gamma
                     (1-p+p e^{-c\ell_\gamma}),\qquad 0\le p\le1.
$$
这是把每圈按概率 $p$ 独立选入后，对该组总占用 $a\cdot v$ 的负向 Laplace 变换。$p=d/N$ 时也就是对原自旋前 $d$ 轴平方振幅读同一变换。对 $s\ge0$ 有格点恒等式
$$
    \mathbb E e^{s E_c}
       = \exp\!\left(c(e^s-1)\sum_i v_i\right)
                                P(1-e^{-s},ce^s).
                                                                    \tag{3}
$$
确实给定一枚圈，
$\mathbb E e^{s F(N_u)}
     =e^{u(e^s-1)}[e^{-s}+(1-e^{-s})e^{-u e^s}]$，
再按总时间为一求乘积。这里的 $E_c$ 不等于 $B_c$。对 $B_c$ 则直接有 $\mathbb E(1-p)^{B_c}=P(p,c)$。特别
$$
  \left.\partial_p^2\log P(p,c)\right|_{p=0}
                    =\operatorname{Var} B_c-\mathbb E B_c
                    =\operatorname{Var} E_c+\mathbb E E_c
                          -2c\,\partial_c\mathbb E E_c .
                                                                    \tag{4}
$$
最后一步用 $\operatorname{Cov}(K_c,E_c)=c\,\partial_c\mathbb E E_c$，给定真空表后对 Poisson 参数微分即可。又 $c\,\partial_c \mathbb EF(N_{c\ell})=c\ell(1-e^{-c\ell})\le2\mathbb EF(N_{c\ell})$。所以 (2) 要求
$$
       \lim_{c\to\infty} c^{-2}\lim_R
             \left.\partial_p^2\log P(p,c)\right|_{p=0}=V>0 .
$$
这是有限图上在 $p=0$ 先微分，再送极限；导数涉及的单圈项除以 $\ell^2$ 后仍为有界连续测试。若能证明 $p=0$ 处上式的二阶导数非正，或其正部至多为 $o(c^2)$，即与 W 的牛顿分支冲突。四分量还有[两枚真实轴上的比较](plane.md#一个负势比较的充分条件)，不涉及非整数分量。

## 只给标记的位置

固定一份有编号的位置表 $x_1,\dots,x_m$，允许重合。令 $\mathcal R_{ij}$ 表含零步在内的[裸路径时间表](../driven/loop.md#指定圈)。每枚圈取一致的随机方向，按相邻标记的循环次序得到置换 $\pi$。给定位置表时，它的概率为
$$
     \kappa^{\#\mathrm{圈}(\pi)}\int
                 \frac{B(\mathbf1-\sum_j T_j)}{B(\mathbf1)}
                          \prod_{j=1}^m\mathcal R_{x_j x_{\pi(j)}}(dT_j).
                                                                    \tag{5}
$$
这时 $E_c=m-\#\mathrm{圈}(\pi)$。具体地，取定一枚有编号循环，在裸圈上让标记按该循环排列，把各位置标记的积分开成相邻段。在径向 Laplace 变换下所得为
$\prod_j(\operatorname{diag}u-J/2)^{-1}_{x_j x_{\pi(j)}}$，
见[裸圈的迹式 (2)](../driven/loop.md#指定圈)。这里固定编号循环时只取一项，循环起点的重复由裸圈的时长分母抵消，按变换上的矩阵迹逐一标号即可。乘回每圈强度及余配分即为 (5)。求和为一也可直接核对，在 Laplace 变换上对 $\det(\operatorname{diag}u-J/2)^{-\kappa}$ 逐个位置作负导数，正给 (5) 的全部置换。逆变换后左侧只多总表各读数的乘积，在总表为一时正是一。给定格点标记位置不改变真空律，因为其 Poisson 参数逐点已确定。

(5) 里的余配分要在所有段一起扣量以后读取。没有把它换成各条只扣自己以后的乘积，也没有从固定位置的置换公式得到所需方差上界。
