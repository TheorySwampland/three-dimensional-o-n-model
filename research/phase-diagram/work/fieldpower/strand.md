# 两块角谐波的交叉导数只付两条实际跨线

研究推导，待复核。三维齐次偶周期盒，$N\ge4$，场 $h$ 沿 $(X+Z)/\sqrt2$，$f=h/\sqrt2$，$0<h\le1$。取[两张圆周](adjoint.md)的分割，先固定四轴外资料，$a_i=X_i^2+Y_i^2,\ b_i=Z_i^2+W_i^2,\ d_i^2=a_i+b_i$。令
$$
 A_k(i)=\langle(X_i+\mathrm iY_i)^k\rangle_a,\qquad
 B_l(i)=\langle(Z_i+\mathrm iW_i)^l\rangle_b.
$$
角度给定半径后分别平均，$\mathbb E$ 表示连同全部半径和四轴外资料一起平均。记 $\partial_j=\partial_{a_j}$，故对第二块求导时 $b_j=d_j^2-a_j$。原图横向核为 $G_{ij}=\langle Y_iY_j\rangle$，$M$ 沿真实场方向取值。

## 任意两端

对固定正整数 $k,l$，有
$$
 \boxed{\begin{aligned}
   \mathbb E\,\partial_j A_k(i)&\le C_k M^k G_{ij},\\
   \mathbb E[(\partial_j A_k(i))(-\partial_i B_l(j))]
                               &\le C_{k,l} M^{k+l}G_{ij}^2 .
 \end{aligned}}                                                       \tag{1}
$$
两导数都取非负方向。这是**同一张真实长度表**上的乘积，允许另外乘有界的非负选取权。若将第二行的 $B_l(j),\partial_i$ 换成 $B_l(i),\partial_j$，不等式同样成立。

固定角图的半径，按实配对从 $i$ 的 $k$ 枚同号外腿走到场端，记这些路的总访问次数表为 $v$，经过 $j$ 包括首尾和零步。把 $A_k(i)$ 的展开逐项乘以 $v_j$，和记为 $U_k(i,j)$。则
$$
                    0\le a_j\partial_j A_k(i)\le U_k(i,j).
                                                                    \tag{2}
$$
下界由圆周 Ginibre。上界把各路全部取出。每种带编号步列的权是正常数乘
$$
      \left(\prod_p a_p^{v_p}\right)
            \frac{\displaystyle\int Z_X((a_p z_p)_p)\,d\gamma_v(z)}
                 {Z_X(a)} .
$$
这里 $Z_X$ 是活动块条件配分，$\gamma_v$ 为独立的 $\operatorname{Beta}(1,v_p)$，$v_p=0$ 时 $z_p=1$。这是[访问时增加两维](bridge.md#路径和长度)对 $k$ 条同号路径的应用，单点原有 $r$ 对普通端时，取出 $v_p$ 对需把分母由 $2^r r!$ 换成 $2^{r+v_p}(r+v_p)!$，留下的比例恰由 $z_p^r$ 的平均和常数 $1/(2^{v_p}v_p!)$ 给出。因 $\log Z_X$ 对各 $\log a_p$ 的 Hessian 是半度数协方差，逐项非负，固定任一 $z$ 后该配分比随 $a_j$ 不增。逐项求导即得上界。有限图中各固定阶的访问标记仍由原指数级数的阶乘控制。

在每一条被选中的路上，沿所选的一次访问切开 $j$ 处的配对，给前段补上 $X-\mathrm iY$，后段补上 $X+\mathrm iY$。前段由 $i$ 到 $j$，后段从 $j$ 到场。其余 $k-1$ 枚标签仍直接到场。切开后配对数从该处的 $r$ 增至 $r+1$，多出两枚外端的半径因子 $a_j$，两段收缩比原来多一份因子二。原权与新权之比为 $(r+1)/a_j$。以指定的两枚新外腿作逆向识别，合并对应两对就恢复了所选访问。故 (2) 上界再除以 $a_j$ 后，只须在新配对图上支付一个局部度数因子和 $a_j^{-2}$。第二块也这样做，付 $b_i^{-2}$ 或 $b_j^{-2}$。

给出接回原图的细节。先取 $i\ne j$。在被切处 $j$，原访问的两枚普通端和两枚新增外端使活动半径的总次数至少为四。因此对 Dirichlet 单点先验，上述 $a_j^{-2}$ 可积，代价只含总度数的固定多项式。第二块若在同一处切开，两个分母可同时这样处理。完整积分各块长度后，得到原球面实配对中的指定连接。每个切开的块恰给一条 $i,j$ 的跨线，其余外腿都通到真实场端。沿真实场投影只给固定的 $1/\sqrt2$ 因子。此处可放宽跨线的指定次序和颜色，保留跨线总数，乘回跨线收缩二的因子。按[指定跨线数 (3)](../pressure/interval.md#指定跨线数)，第一行使用 $k+2$ 枚外腿和一次跨线，第二行用 $k+l+4$ 枚外腿和两次跨线。局部度数费用由该处的放大法吸收，正给出 (1)。若 $i=j$，可直接将本点角图半径置为一，用局部度数界估计同号荷的本点导数，两个块的外腿各自到场，另用 $G_{ii}\gtrsim1$ 即可。

## 真实格点上的求和

由正场横向红外的去零模界，
$$
                \sum_j G_{ij}^2 \le C\sqrt\chi + C\chi^2/V ,
                    \qquad \chi=M/h.
                                                                    \tag{3}
$$
取 Fourier 变换 $\widehat G(k)=\sum_j e^{\mathrm i k\cdot(j-i)}G_{ij}$，横向[梯度高斯支配](../center/weaker.md#二值探针下的谱估计)给 $\widehat G(k)\le C |k|^{-2}$ 于 $k\ne0$，而 $G\ge0$ 给 $\widehat G(k)\le\chi$。Parseval 后，零模付 $\chi^2/V$，非零模按 $|k|$ 二进分层，每层模数除以 $V$ 至多为 $C|k|^3$，用两界取小即得。

因此在[原幂同阶序列](pressure.md)上，取周期充分大，两份二次谐波的交叉导数满足
$$
       \sum_j \mathbb E[(\partial_j A_2(i))(-\partial_i B_2(j))]
                                          \lesssim u^{17}.          \tag{4}
$$
这比 $h(M-hM')\asymp u^{16}$ 小一个 $u$。上界用于谐波的交叉导数，未把实际热响应的二阶导数当成它们。

## 两算子的混合项

取 $z_i=\log(a_i/b_i)$，$\nabla_i=\partial_{z_i}$，令 $\rho$ 为给定四轴外资料后在这些坐标下的密度。对向量场 $v$ 写
$$
          D(v)=-\rho^{-1}\sum_i\nabla_i(\rho v_i).
$$
将 $v_i=A_2(i),\ w_i=B_2(i)$ 代入，有
$$
 \boxed{\quad
  -\mathbb E[D(v)D(w)]\ \ge\
    \mathbb E\sum_{i\ne j}
        A_2(i) B_2(j)\nabla_i\nabla_j\log\rho-C V M^4 .
       \quad}                                                        \tag{5}
$$
事实上[实散度的平方展开](fisher.md#散度中可扣除的部分)给
$$
   -\mathbb E[D(v)D(w)]
     =\mathbb E\sum_{ij}\left[
        (\nabla_j A_2(i))(-\nabla_i B_2(j))
                 +A_2(i)B_2(j)\nabla_i\nabla_j\log\rho\right].
$$
第一项由 (1) 至多 $CVM^4\sum_j G_{ij}^2$，非负。对角的密度项由 $|\nabla_i^2\log\rho|\le C$ 和 $\mathbb E A_2(i)B_2(i)\le M^4$ 控制，异点的密度项由 Ginibre 非负。

这里仍缺异点曲率项的上界。此外 $v,w$ 分别取自两张图，它们的和不等于[共同转动的速度](../resample/divergence.md#实散度的二次型)，不能将 (5) 直接放到该速度的散度分解中。
