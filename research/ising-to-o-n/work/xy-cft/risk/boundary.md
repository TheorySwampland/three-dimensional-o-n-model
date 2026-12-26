# 真盒荷系数的强极限与球面初级态的有界性

**条件推导，待复核。** 取[真边缘荷系数 (1)](principal.md)的前提。固定 $k\ge1$，记 $L=L_k$。磁场、真格谐波按[分离二点为一](../harmonic.md)的单位，径向空间中带第 $k$ 荷的单位最低态记为 $\Omega_k$。令 $C=(-1,1)^3$，$\mathbb B_R$ 为半径 $R$ 的欧氏球，$P_D$ 为给定开域 $D$ 内全部极限磁场的条件期望。

## 无穷远插入在局部的代表

由[开缓冲区分隔](../entropy/domain.md#球面与立方体)及[反演在接缝上平凡](../../ising-iii/germ.md)，径向空间与单位球面零厚度接缝的普通 $L^2$ 等距。写 $Z_k$ 为 $\Omega_k$ 在该模型中的随机变量，$\mathscr D_R$ 为保律的伸缩，支撑乘 $R$。置
$$
        Z_k(R)=R^L\mathscr D_R Z_k,\qquad
        B_k(D)=P_D Z_k(R)\quad(D\subset\mathbb B_R).
$$
$B_k(D)$ 与所取 $R$ 无关，且 $B_k(\mathbb B_R)=Z_k(R)$。事实上对 $s<R$，
$$
                   P_{\mathbb B_s} Z_k(R)= Z_k(s)
$$
由反演和接缝上的径向半群给出，反向穿过两球的倍数为 $(s/R)^L$。对球内二阶读数 $F$，按单位球坐标将其对应的径向态记作 $[F]_R$，有
$$
       E[F\overline{B_k(D)}]=R^L\langle\Omega_k,[F]_R\rangle
                \qquad(F\in L^2(\mathcal M(D))).
                                                                    \tag{1}
$$
内积对第二变量线性。右侧正是和 $\bar\Omega_k(\infty)$ 的配对。对互离磁窗词，可将远点 $Me_1$ 反演到球内，再令 $M\to\infty$，等价于
$\lim_M M^{2L}\langle F\bar\Omega_k(Me_1)\rangle$。这里并未给高荷点插入指定普通随机变量。

## 从真实表面预测

取格距 $1/r$。在任意使磁场几乎处处收敛的耦合上，有
$$
 \boxed{\qquad B_{k,r}\longrightarrow B_k(C)
                      \quad\text{强收敛于所有 }L^q,\quad q<\infty .
       \qquad}                                                       \tag{2}
$$
$B_k(C)$ 只读 $\partial C$ 的任意正宽内薄层。原格 $B_{k,r}$ 只读一层真正的立方表。

先取 $C$ 内递增生成磁场的固定有限连续性分箱 $\mathcal U_j$，格点对应为 $\mathcal U_{r,j}$。由[一维近似的系数误差 (2)](../fused.md)，任意 $Q_r$ 内模至多二的读数 $F$ 满足
$$
  \left|E[F\bar B_{k,r}]
       -\frac{u_k(r)}{u_k(Mr)^2} E[F\bar z_{Mre_1}^k]\right|
                                     \le C M^{-\eta}
                  \qquad(M\ge128 \text{ 为整数}).                   \tag{3}
$$
先对 $F$ 取该荷投影即可，$\eta$ 可取任意 $0<\eta<g_k$。

取 $F=H-E[H\mid\mathcal U_{r,j}]$，$\|H\|_\infty\le1$。第二项中用远点周围半径 $\lfloor Mr/4\rfloor$ 的真壳预测该点。预测的上确界至多 $C u_k(Mr)$。固定 $M$ 时后面的倍率
$u_k(r)/u_k(Mr)$ 有界，预测只读 $Q_{2r}$ 外部。因此由[内外分离密度的一阶强收敛](../pressure/kernel.md#结论)，第二项在先送 $r\to\infty$ 再送 $j\to\infty$ 的意义下对 $H$ 一致趋零。具体地，用内部有限分箱对分离密度作一阶逼近，在近似项中含 $F$ 的积分为零。所需 (S) 由[(P) 与完整屏蔽](../screen/inside.md#一个镜像盒足以判定闭合壳屏蔽)给出。对 (3) 取上确界，再令 $M\to\infty$，得
$$
   \lim_{j\to\infty}\limsup_{r\to\infty}
       \big\|B_{k,r}-E[B_{k,r}\mid\mathcal U_{r,j}]\big\|_1=0 .      \tag{4}
$$

沿任意子列再选子列使每张有限表的各箱积分收敛。由统一上界、固定分箱收敛和 (4)，得到磁场上的强极限 $B$，$|B|\le C_k$。对 $C$ 内支撑互离的光滑磁窗乘积 $F$，把 (3) 用于其格点版 $F_r$，常数可依赖 $F$。确实[系数误差](../fused.md)所付的是四倍自由盒下预测绝对一阶矩，由复 Wick、增边和各单窗矩界一致控制。于是
$$
 \begin{aligned}
 E[F\bar B]
     &=\lim_{M\to\infty}\lim_{r\to\infty}
             {u_k(r)^2\over u_k(Mr)^2}\,
                   E[F_r\,\overline{O_{k,r}(Me_1)}]\\
     &=\lim_{M\to\infty} M^{2L}\langle F\bar\Omega_k(Me_1)\rangle
       =E[F\overline{B_k(C)}].
 \end{aligned}
$$
第二步用[真荷与磁窗的联合分离极限](../harmonic.md)。互离窗词的线性包在局部二阶空间稠密。可先对任意磁多项式用细网格分窗，舍弃有两腿落在同格的项，误差平方由 Wick 和二点可积性趋零，再把有限片间留缝光滑化。故 $B=B_k(C)$，得到 (2)。最后，由 $Z_k(R)$ 可读自足够大的球外和立方壳的开缓冲分隔，$P_C Z_k(R)$ 可读自任意内薄层。

## 球面上界与形状常数

由 (2) 及 $P_{\mathbb B_1} B_k(C)=Z_k$ 有
$$
  \boxed{\quad
          \|Z_k\|_2=1,\quad \|Z_k\|_\infty\le C_k,\qquad
          b_k(C):=\lim_r E|B_{k,r}|^2=E|B_k(C)|^2,
                \quad 1<b_k(C)<3^L .
       \quad}                                                        \tag{5}
$$
特别地，任一 $D\subset\mathbb B_R$ 的无穷远荷系数满足 $\|B_k(D)\|_\infty\le C_kR^L$。

解释严格不等式。夹逼的非严格版本来自 $\mathbb B_1\subset C\subset\mathbb B_{\sqrt3}$。取 $x\in C$，$|x|>1$，以及 $d>0$ 使 $\mathbb B(x,d)\Subset C\setminus\overline{\mathbb B_1}$。令
$$
               F_{x,d}=d^{-L}\mathscr T_x\mathscr D_d Z_k ,
$$
其中 $\mathscr T_x$ 为平移。对小球外的读数，它表示中心的 $\Omega_k(x)$，因为将一个中心点插入换到半径 $d$ 的单位球坐标正给 $d^{-L}\Omega_k$。特别有
$$
  E[F_{x,d}\overline{B_k(C)}]=1,\qquad
  E[F_{x,d}\bar Z_k]=|x|^{-2L}.
$$
这些配对也可在各小球内先用磁窗逼近径向向量，再由[两径向态的分离配对](../stress/radial.md#两个任意径向态的分离配对)得到。投影勾股与 Cauchy 给
$b_k(C)\ge 1+d^{2L}(1-|x|^{-2L})^2$。

若上界取等，则 $Z_k(\sqrt3)=B_k(C)$ 已可由立方体内部读取。令 $x$ 在 $\overline C^c$ 内变动，将 $d$ 取到足够小。函数
$$
             f(x)=E[F_{x,d}\overline{B_k(C)}]
$$
不依赖 $d$，且实解析。具体地在任一互离于 $\overline C$ 的小球中，将 $B_k(C)$ 从外侧投到该球面，另一侧中心态的平移由[能带生成元界 (2)](../stress/radial.md#截能生成元)给出局部收敛幂级数。若上述取等成立，则 $f=1$ 在 $\mathbb B_{\sqrt3}\setminus\overline C$ 上成立，而对 $|x|>\sqrt3$ 有 $f(x)=3^L|x|^{-2L}$。这与连通域上的实解析性矛盾。

特别对两只原格立方体，若 $r,s\to\infty$ 且 $\max(r,s)/|x-y|\to0$，则由[真盒互信息 (3)](principal.md)
$$
     I(U:V)\sim b_1(C)^2
            \left({E[z_x\bar z_y]\over u_1(r)u_1(s)}\right)^2 .
$$
这里只对立方体真角取极限。单位球面的常数一来自连续场的接缝等距，不能单由内外包含关系就传给原格欧氏球。
