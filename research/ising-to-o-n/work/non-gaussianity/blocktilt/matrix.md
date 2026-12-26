# 单侧预测的矩阵检验排除更宽的饱和范围

**研究推导，待复核。** 取三维零场最近邻单位球面，固定有限 $N\ge5$，在[偶周期磁化率端点](../../continuity/endpoint.md)依次取周期热力学极限及 W 和可积二荷纪录的共同子列。沿用[反演与尺度平均](../duplicate/energy.md)的记号，
$$
          j(t)=tG(te_1),\qquad
          a=\limsup_{t\downarrow0}\frac{\log j(t)}{\log(1/t)}
                          \in[0,1/2).
$$

若 $K=4\alpha^2G^2$ 在全部正距离成立，则必须有
$$
 \boxed{\quad
     I_{2+2a}\ \ge\
          N(1-25a/144)+
          (N+1+2/N)\frac65
              \left(\frac{24}{5C_*}\right)^{4a},
      \qquad
       I_\lambda=\frac{72\cdot 2^{-\lambda}}
                    {(3-\lambda)(4-\lambda)(6-\lambda)} ,
      \quad}                                                         \tag{1}
$$
其中 $C_* =10/7+2\sqrt{12/7}+1152/1225<5$。特别地，
$$
            \boxed{\quad a\le5/13\quad\Longrightarrow\quad
                         K\not\equiv 4\alpha^2G^2 .\quad}           \tag{2}
$$
对每个固定 $a<1/2$，(1) 还给出允许饱和的分量数上界。这里不把 $a$ 识别成格点增长指数，也没有由非饱和推出余项消失。

## 条件矩阵

反设饱和，使用[未去迹的余场](trace.md) $H$，按 $a_0^\top H a_0=H_{a_0}$ 约定矩阵元。写 $L=H/\alpha$。其二、三点就是实高斯矩阵场 $\frac12{:XX^\top:}$ 的相应矩，即对实对称矩阵 $P,Q,R$，
$$
 \begin{aligned}
    \mathbb E[L_P(x)L_Q(y)]&=\tfrac12\operatorname{tr}(PQ)G_{xy}^2,\\
    \mathbb E[L_P(x)L_Q(y)L_R(z)]&=\operatorname{tr}(PQR)G_{xy}G_{yz}G_{zx},
                           \qquad L_P=\operatorname{tr}(P L).
 \end{aligned}                                                       \tag{3}
$$
对同一基中对角阵，三阶用[条件矩 (8)–(9)](trace.md#条件矩和指数)，含不同轴的项有至少一根色只出现一次，另两根可作被动资料。一般情形先对第一矩阵对角化。其余两矩阵的非对角元只有相同指标对的两项能留下，由基轴反射即知。若两者同取 $ij$ 非对角方向，交换 $i,j$ 可把第一矩阵在这两处的对角系数换成平均，此时可在该平面转动 $45$ 度回到全对角。这证明了 (3)。

在正侧取 $x$，写 $h=G(x-\theta x)$，$\theta$ 为零层反射。固定一根轴 $n$，在 $n^\perp$ 内用 $d=N-1$ 维的压缩矩阵 $B$ 表示 $L$，取开负侧光滑紧支非负窗 $w$。对任意实 $c$，取向量
$$
                       V=c e_1+B(w)e_1\in n^\perp .
$$
这里 $e_1$ 表其中一根内部轴。由[单侧预测 (2)](../onset/reflection.md#一项可观测的差)，
$$
     \mathbb E[V^\top B(x)V]
          \le \tfrac h2\mathbb E |V|^2+
                       \mathbb E[L_{nn}(x)|V|^2]
          =\tfrac h2\mathbb E|V|^2 .                               \tag{4}
$$
确实 $B(w)$ 可由支在 $n^\perp$ 内的余项局部窗读出，用[单色恢复 (7)](trace.md#单独恢复余项的一次迹)。对任一确定单位向量 $b\in n^\perp$，单侧预测给 $L_{bb}-L_{nn}$ 的预测上界，因为另减的 $n$ 轴磁平方与读数独立。按可数稠密方向一起取版本得到二次型上界。先对 $V$ 截断，再用各阶矩撤去。取点时可先配正侧概率窗。等号处用 (3)，$L_{nn}$ 对所有只含 $B$ 的至多二次测试配对为零。

记
$$
       J=\int w(y)G_{xy}^2\,dy,\qquad
       T=\iint w(y)w(z)G_{xy}G_{yz}G_{zx}\,dy\,dz ,
       \qquad I=(w,w)_{G^2}.
$$
展开 (4)，由 (3) 得
$$
      \frac{d+1}{2}cJ+\frac{d^2+3d+4}{8}T
                           \le\frac h2\left(c^2+\frac{d+1}4 I\right).
$$
三次项中 $\sum_{i,j} L_{1i}(y)L_{ij}(x)L_{j1}(z)$ 有 $(d-1)(d-2)$ 项三个指标互异，$3(d-1)$ 项恰两个相同，一项全同，系数依次为 $1/8,1/4,1$。对 $c$ 优化，得
$$
        \boxed{\qquad N J^2+(N+1+2/N)hT\le h^2 I .\qquad}           \tag{5}
$$

## 反演后的三点项

仍按[半空间反演](../duplicate/energy.md#半空间的反演)取 $x=te_1/2$，$A,B$ 独立同律，分布为开单位球内一份光滑紧支概率 $\mu$，下文 $B$ 不再是矩阵。置
$$
    r=|e_1+A|,\quad s=|e_1+B|,\quad D=|A-B|,\quad
    y=x-t(e_1+A)/r^2 .
$$
$w(y)\,dy$ 取 $(t/r)^2r^{-2a}d\mu(A)$ 的推前。对 $B$ 同样得到 $z$。此时
$$
    hT=\mathbb E_\mu
      \frac{j(t)j(t/r)j(t/s)j(tD/(rs))}
                         {(rs)^{2a}D}.
$$
取[尺度平均](../duplicate/energy.md#按尺度平均)的 $d\sigma_k$，它满足
$\int j(ct)^4d\sigma_k(t)\to c^{-4a}$ 于每个 $c>0$。同一页的 Hölder 上界和对数凸下界给
$$
    \limsup_k\int h^2 I\,d\sigma_k\le\mathbb E_\mu D^{-2-2a},\qquad
    \liminf_k\int J^2\,d\sigma_k\ge1-a\operatorname{Var}_\mu(\log r).
$$
对三点项需要相反方向，用 $j$ 对数凸，在四个自变量的均值上用 $j^4$ 下控。于是 Fatou 给
$$
      \liminf_k\int hT\,d\sigma_k\ge
        \mathbb E_\mu\frac1D
         \left(\frac4{\sqrt{rs}+\sqrt{r/s}+\sqrt{s/r}+D/\sqrt{rs}}
                                                 \right)^{4a}.
                                                                    \tag{6}
$$
该式可直接在 $A,B$ 上积，不必另假定磁核有纯幂渐近。

将这些估计代入 (5)，让 $\mu$ 通过一致有界的光滑内截断趋于单位球的均匀概率。右端上界中 $2+2a<3$ 足以使用支配收敛，其余正项可用 Fatou，$\log r$ 的二次积分收敛。此时
$$
       \mathbb E D^{-\lambda}=I_\lambda,\qquad
       \operatorname{Var}(\log r)=25/144
$$
由[两球体积公式](../duplicate/energy.md#有正距离的缺口)得到。给定 $A$ 后，$D^{-1}$ 的均值是 $(3-|A|^2)/2$。给定 $|A|=u$ 后，$r$ 和 $1/r$ 的均值分别为 $1+u^2/3$ 和一，直接对球面夹角积分即可。因此
$$
      \mathbb E[r/D]=10/7,\qquad
      \mathbb E[1/(rD)]=6/5,\qquad
      (\mathbb E r^{-1/2})^2=1152/1225 .
$$
末式用 $r/2$ 的密度 $12u^2(1-u)$。将 (6) 的括号内分母记作 $C$。首项用算术平均，中间两项用 Cauchy，得到 $\mathbb E[C/D]\le C_*$。用权 $D^{-1}/I_1$ 及凸函数 $(4/u)^{4a}$ 的 Jensen 不等式，(6) 的右端至少为
$$
                      I_1(4I_1/C_*)^{4a},\qquad I_1=6/5.
$$
这就给出 (1)。

最后，$I_\lambda$ 在 $1\le\lambda<3$ 单调增加。若 $a\le5/13$，则由 $2^{-36/13}<37/250$，(1) 左端至多 $I_{36/13}<11.62$。而 (1) 右端大于
$$
          5(1-125/1872)+\frac{32}5\frac65(24/25)^2>11.74 .
$$
这证明了 (2)。
