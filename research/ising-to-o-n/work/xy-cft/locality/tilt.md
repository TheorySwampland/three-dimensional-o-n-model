# 后验双抽样允许对整个实验任意增权

**研究推导，待复核。** 取[四次迹有限](schatten.md)的磁场与观测测度。任取有限格胞表，以 $U$ 表其两色磁信号，$A=E UU^\top=G\otimes I_2$。记 $V=\sqrt t\,U$、$M=t A$，$Y=V+N$，$N$ 是独立标准高斯。令 $Z$ 为取自另一半空间的任意真资料及独立噪声，与全部格胞用一张平面隔开、两侧各留 $\delta$ 间距，$0<\delta\le1$。可取 $Z$ 为空。令 $P$ 为 $(Z,V,Y)$ 的真联合律，$\lambda=P_Z$，$\Gamma=\mathcal N(0,I+M)$。则对任意概率增权 $Q\ll P$、任意 $\epsilon>0$，
$$
  \boxed{\quad
      D(Q_{Z,Y}\Vert\lambda\otimes\Gamma)
               \le (2+\epsilon)D(Q\Vert P)+C_{T,\epsilon}(1+\delta^{-q}),
                            \qquad 0\le t\le T .
        \quad}                                                     \tag{1}
$$
常数与表无关，对固定观测测度的所有子测度一致。特别 $p=dP_{Z,Y}/d(\lambda\otimes\Gamma)$ 在任意固定阶 $1<b<2$ 有一致的 $L^b$ 上界。这里即使 $\operatorname{Tr}A^2$ 发散，也没有把它带到余项。后续可再[放大精度](likelihood.md)取得所有正阶矩。

## 允许任意改变噪声的恒等变分

以下先取有界密度的增权，余者截断及下半连续性即可。记 $H=D(Q\Vert P)$，$H_Z=D(Q_Z\Vert\lambda)$。在原律中给定 $Z$ 后抽两份独立信号 $V,V'$，令
$$
         B_Z=\log E_P[e^{V\cdot V'}\mid Z],\quad
         C=M(I+2M)^{-1},\quad L=I-C,\quad K_0=M(I+M)^{-1}.
$$
给定 $Z=z$，在 $Q$ 下先读 $Y$ 再从 $Q_{V\mid Y,z}$ 独立抽两份 $V_1,V_2$。用下列分布作参考：先从 $P_{V\mid z}^{\otimes2}$ 以 $\exp(V_1\cdot V_2-B_z)$ 增权，再以高斯 $\mathcal N(L(V_1+V_2),L)$ 给出 $Y$。相对熵非负给
$$
 \begin{aligned}
      D(Q_{Z,Y}\Vert\lambda\otimes\Gamma)
       \le{}&2H-H_Z+E_Q B_Z+\log\det(I+M)-\tfrac12\log\det(I+2M)\\
        &- E_Q[V^\top C V+m^\top C m],\qquad m=E_Q[V\mid Z,Y].
 \end{aligned}                                                       \tag{2}
$$
这是[原后验双抽样](../charge/posterior.md#证明)对噪声也任意增权的版本。具体把两份律都相对 $P_{V\mid z}^{\otimes2}$ 乘标准噪声写出。两次使用
$$
  D(Q_{V,Y\mid z}\Vert P_{V,Y\mid z})
       =D(Q_{Y\mid z}\Vert\gamma)
             +E_Q[D(Q_{V\mid Y,z}\Vert P_{V\mid z})\mid z]
             -E_Q[Y\cdot V-|V|^2/2\mid z].
$$
参考高斯的对数密度中有 $Y\cdot(V_1+V_2)$，恰消去这两份交叉项。又 $L^{-1}=I+K_0$，故 $Y^\top K_0Y$ 在改用 $\Gamma$ 时完全消去。余下的两份信号给 (2)，没有假设 $Q$ 下噪声仍是独立高斯。

由[条件镜像重叠 (2)](posterior.md#与全部已知资料可由一张平面隔开时)及[四次迹版本](schatten.md#用正预解式选择辅助窗)，
$$
            E_Q B_Z\le H_Z+\log E_P e^{B_Z}
                     \le H_Z+\tfrac12\operatorname{Tr}M^2
                                           +C_T(1+\delta^{-q}).     \tag{3}
$$

## 线性试验与精确抵消

给定小常数 $b>0$，令 $K=K_0\mathbf1_{M\le b}$ 为谱截断。因 $C$ 半正定，取 $K Y$ 作预测给
$$
         E_Q[V^\top C V+m^\top C m]\ge E_Q R,\qquad
    R=V^\top C V+2V^\top C K Y-Y^\top K C K Y .
$$
写 $N=Y-V$，则
$$
 R=V^\top D V+2V^\top B N-N^\top J N,\quad
    D=C(I+2K-K^2),\quad B=CK(I-K),\quad J=CK^2 .
$$
均为 $M$ 的函数。对标量直接算得
$$
 \begin{gathered}
    0\preceq M-D\preceq C_b M^3,\qquad
          0\preceq B\preceq M^2,\qquad
       \|J\|\le b^3,\qquad \operatorname{Tr}J^2\le C_T,\\
      \log\det(I+M)-\tfrac12\log\det(I+2M)+\operatorname{Tr}J
                       \le\tfrac12\operatorname{Tr}M^2+C\operatorname{Tr}M^4 .
 \end{gathered}                                                       \tag{4}
$$
最后一行在不截断时三次项恰消去，截断只会减小 $J$。第一行在 $M>b$ 上可用 $M\le b^{-2} M^3$。因此 $E_P R=\operatorname{Tr}(D M)-\operatorname{Tr}J$，与 (2)、(3) 合并只需
$$
             \log E_P e^{a(E_P R-R)}\le C_{T,a}
           \quad\text{当 } a>0\text{ 固定且 }b=b(a)\text{ 充分小}.    \tag{5}
$$
取 $a=1/\epsilon$ 再按熵变分即得 (1)。

## 二次量的指数矩

先说明原信号下的两个一致界。对任意固定 $c>0$，
$$
        E e^{c(\operatorname{Tr}M^2-V^\top M V)}\le C_{T,c},
                \qquad E e^{c V^\top M^3 V}\le C_{T,c}.               \tag{6}
$$
将 Riesz 核写成 $e^{-s|x-y|^2}$ 的正积分，按 $s\le L$ 及 $s>L$ 分两部分，将 $M$ 分成 $M_0+M_1$。两部分都半正定且逐项非负。$M_0$ 的迹至多 $C_{T,L}$，因其核有界。$M_1$ 的四阶 Schatten 范数一致趋零，因原核四次迹有限，对四点积分用支配收敛，再作子测度和格胞压缩。以下 $\|\cdot\|_{S_4}$ 指四阶 Schatten 范数。

对偶数 $n\ge2$，由[双副本翻转](../concentration/parity.md#双副本差)，
$$
       \|V^\top M_1 V-\operatorname{Tr}(M_1 M)\|_n
                     \le C n \|M_1\|_{S_4}\|M\|_{S_4}.               \tag{7}
$$
确实用独立副本及 Jensen，把 $n$ 个二腿磁词同时换成双副本差，每个词在最终配对里两腿都必须外出。把所有格胞指标和非负权 $M_1$ 求和，每圈长度 $l\ge2$ 给单色矩阵的 $\operatorname{Tr}((M_1 M)^l)$，按 Schatten Hölder 至多 $(\|M_1\|_{S_4}\|M\|_{S_4})^l$。颜色可全放开，每腿只付固定倍；配对数至多 $(2n)^n$。这证明 (7)。取 $L$ 足够大使 (7) 的系数充分小，按阶数求和可吸收 $c$。$M_0$ 部分舍去非正的二次量，中心常数至多 $\|M\|\operatorname{Tr}M_0$，故得 (6) 第一项。

第二项把 $M^3$ 分成 $M M_0 M$ 和 $M M_1 M$。前者迹有界，按谱分解及 Jensen，只需单位窗的一致任意平方指数矩，见[四次迹的正窗结论 (2)](schatten.md#四次迹给出足够多的上质量点)。后者逐项非负，在指数中用普通 Wick 逐项放大到同协方差高斯。高斯二次量的均值 $\operatorname{Tr}(M_1 M^3)$ 可一致任意小，由 Schatten Hölder。故任意固定 $2c$ 的指数矩有界，按 Cauchy 得 (6)。

现在用 (4) 把 $E_P R-R$ 中的信号部分上界为
$\operatorname{Tr}M^2-V^\top M V+C_b V^\top M^3 V$。交叉项先对独立高斯 $N$ 积分，只产生常数倍的 $V^\top B^2 V$，$B^2$ 的迹由四次迹控制，故仍由单位窗的任意平方指数矩支付。最后 $N^\top J N-\operatorname{Tr}J$ 用高斯行列式，选 $b$ 充分小使指数率乘 $\|J\|$ 足够小，余项由 $\operatorname{Tr}J^2$ 控制。三部分用 Hölder 即证 (5)。

## 从熵变分回到似然

在 (1) 中只用依赖 $Z,Y$ 的增权，记其边缘为 $Q'$，此时 $D(Q\Vert P)=D(Q'\Vert P_{Z,Y})$。于是
$$
             E_{Q'}\log p\le(1+\epsilon) D(Q'\Vert P_{Z,Y})
                                      + C_{T,\epsilon}(1+\delta^{-q}).
$$
用截断的 $\log p$ 作指数变分，得到
$\log\int p^{1+1/(1+\epsilon)}d(\lambda\otimes\Gamma)\le C'_{T,\epsilon}(1+\delta^{-q})$。该结论沿递增格胞表取极限保持。
