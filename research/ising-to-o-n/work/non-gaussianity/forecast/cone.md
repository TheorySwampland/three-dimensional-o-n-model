# 最近磁根以内的任意复色场与逐行总变差

**研究推导，待复核。** 在[最近根二点估计](first.md#结论)的零场有限图上，允许逐点改动方向及强度。这里的二点列在取模后求和，第二端可以按第一端另选。与[同一实场的逐项比较](../spur/field.md#单窗亏损控制任意分量的全部受控横向二点)相比，本页在全部复色上作估计，所用的小场区由首根决定。另给同轴场沿整个首根盘的算子结论。

## 结论

固定有限 $N\ge2$，$s_i$ 为实际自旋，$G$ 为单色零场二点。令 $f\ge0$，$G(f,f)=1$，取
$$
  \langle e^{t X_f}\rangle=\prod_j(1+\gamma_j t^2/2),\qquad
       \lambda=\max_j\gamma_j,\qquad D=\sum_j\gamma_j^2,\qquad
       h_i=(Gf)_i,\qquad\mu_i=f_i h_i .
$$
$X_f$ 是第一色的线性读数，$\mu$ 为概率。允许任意复色格窗 $H$，逐点 Hermite 模 $|H_i|\le f_i$，按 $\exp(t\sum H_i\cdot s_i)$ 归一。以 $\Sigma(t)$ 记全部颜色的双线性协方差，令
$$
      L=\Sigma(t)-\Sigma(0),\qquad
      r_i(t)=h_i^{-1}\sum_j f_j\|L_{ij}\|_{\rm HS}.
$$
矩阵元按颜色块读取。零 $h_i$ 处行比取零，此时分子也为零。

存在 $c_N,C_N>0$，在 $|t|\sqrt\lambda\le c_N$ 的复盘上配分非零，且
$$
  \boxed{\qquad
       \sup_i r_i(t)\le C_N |t|^2\lambda,\qquad
       \sum_i\mu_i r_i(t)^2\le C_N |t|^4\lambda D .
     \qquad}                                                       \tag{1}
$$
特别若 $D=o(\lambda)$，在这个尺度的所有场下，协方差之差均有
$\sum_{i,j}f_i f_j\|L_{ij}\|_{\rm HS}\to0$。按 $G(f,f)=1$ 的单位，$\lambda$ 在 $[D,\sqrt D]$ 内。这里并不需要 $\lambda$ 与 $\sqrt D$ 同阶。

下面固定 $H=f e_1$，只在 $\mu$ 支撑上取
$$
      k_{ij}=G(i,j)/(h_i h_j),\qquad \mathcal L_{ij}=L_{ij}/(h_i h_j).
$$
若对某个 $p>1$ 有 $\sup_i\sum_j\mu_j k_{ij}^p\le C_p$，记 $a=1-1/p$。对每个 $0<r<1$，
$$
  \boxed{\quad
   \sup_{|t|\sqrt{\lambda/2}\le r}
       \|\mathcal L\|_{L^2(\mu)\to L^2(\mu)}
          \lesssim_{p,C_p,r}
              (D/\lambda)^{a/(2+2a)} .
      \quad}                                                        \tag{2}
$$
算子也作用在颜色上。这里整段复盘使用[实纵向与虚荷源](first.md)的比较。未将 (2) 移到任意变色场上。

## 实锥上一根自由指标

用实锥坐标 $U_i=(-\mathrm i s_i^1,s_i^\perp)$。记 $F\succeq0$ 表示逐点在实闭未来锥，$F_i^1\ge |F_i^\perp|$。取 $F_0=f e_1$，在
$0\preceq F\preceq A F_0$ 上记 $W_F=\sum F_i^\top U_i$。以 $Z_i$ 表单点另一实闭未来锥读数，方向的模至多二。

先记 $d=\sqrt{\lambda/2}$。沿 $W_F$ 的最近根模倒数至多 $A d$，全部倒根的四次和至多 $A^4 D/2$。事实上在[实锥逼近](../../continuity/cone-source.md#实铁磁图)上，将 $F,A F_0-F$ 作为两个正方向。由[两方向表示](../largefield/gauss.md#两个正方向之间的矩阵)，配分表示成
$\det(B+xP+yQ)/\det B$，其中 $B$ 实对称可逆，$P,Q\succeq0$。$P^{1/2}B^{-1}P^{1/2}$ 是 $(P+Q)^{1/2}B^{-1}(P+Q)^{1/2}$ 的收缩合同，因为 $P\preceq P+Q$。于是算子范数及四阶 Schatten 范数均不增。取极限时最近根用紧集收敛，四次和用对数四阶系数。上述总方向的配分是 $\prod_j(1-A^2\gamma_j x^2/2)$，计入两侧实根得到所述界。

置
$$
    M_i(s,F)=\frac{\langle Z_i e^{s W_F}\rangle}
                       {\langle e^{s W_F}\rangle},\qquad
     b_{i,l}(F)=-[s^{2l+1}]M_i(s,F),\qquad b_i=b_{i,1}.
$$
由[一根附加方向的交错 (3)](palette.md#同一根场的全部次数)有
$$
   0\le b_{i,l}(F)\le (A d)^{2l-2} b_i(F) \quad(l\ge1),\qquad
       0\le b_i(F)\le (A d)^2 b_{i,0}(F)\lesssim A^3\lambda h_i .
                                                                    \tag{3}
$$
该处用的上半平面有理函数，所有真极点来自配分，因而可保留刚算出的最近根；一次项只用 $G$ 逐项非负。

若还满足 $F\succeq\epsilon F_0$，则
$$
                      \sum_i f_i b_i(F)\lesssim A^4 D/\epsilon .   \tag{4}
$$
确实三次系数的负值对新增读数是一个线性泛函，在实闭未来锥上非负。令 $Z_i=z_i^\top U_i$，逐点有 $f_i z_i\preceq4 f_i e_1\preceq(4/\epsilon)F_i$。把新增读数改成 $W_F$，所得三次系数的负值正是全部倒根的四次和。这里的 $z_i$ 可随位置选。

## 另一端事后按行选择

固定 $F$ 在上述内区。给定 $i$，允许任取实列 $V$，逐点 $|V_j|\le f_j$。取常数 $c_0>0$ 足够小，使 $F+uV$ 在 $|u|\le2c_0$ 时仍满足上述条件，允许下界减半和上界改为 $A'=A+4c_0$。由 (3)，
$$
       0\le b_i(F+uV)\le C \lambda h_i \qquad(|u|\le2c_0).
$$
这是 $u$ 的三次多项式。若 $M=C\lambda h_i$，则在 $|u|\le c_0$，
$$
            b_i(F+uV)\lesssim b_i(F)+M u^2.                        \tag{5}
$$
事实上二阶导数由固定区间插值至多为 $C' M$。在两侧取步长 $c_0\sqrt{b_i(F)/M}$，由非负性得原点导数至多为 $C''\sqrt{M b_i(F)}$。零值的情形直接可得。(5) 的常数允许依赖 $c_0$。

在刚选用的短区间上，由 (3)、(5) 得 $b_{i,l}(F+uV)$ 的上界
$C(A'd)^{2l-2} b_i(F)$。在该区间作 Markov 一阶导数估计，得到
$$
    \sup_{|V_j|\le f_j}
         |D_V b_{i,l}(F)|
       \lesssim (2l+1)^2(A'd)^{2l-2}
                            \sqrt{\lambda h_i b_i(F)}
                                     \qquad(l\ge1).                  \tag{6}
$$
若 $b_i(F)=0$，由 (3) 及非负性各导数都为零。对复 $V$ 拆实虚两份即可。

将 $D_V M_i(s,F)$ 除以 $s$，它是 $Z_i$ 与 $W_V$ 的双线性协方差。去掉常数项后，(6) 正好给出一次选择整行的绝对和的估计。事实上固定 $Z_i$，对 $V$ 的上确界就是另一端按 $f_j$ 加权的复色向量模之和。再用固定有限个 $Z_i$ 张成颜色空间即得到 Hilbert–Schmidt 块的版本。用 (3) 得逐行界，用 (4) 求平方平均，故在 $|s| A'd\le r'<1$ 成立 (1) 的两式，常数依赖于固定的锥内区及 $r'$。特别取 $F=F_0$ 时可先给定 $r<1$，再令 $A=1$，选取足够小的 $c_0$ 使 $r A'<1$，这给整个 $|s|d\le r$ 的估计。

对任意复色 $H$，将所测线性型换成 $U$ 坐标，得到复列 $F_*$，仍有 $|(F_*)_i|\le f_i$。取
$$
              F=F_0+x\Re F_*+y\Im F_*
$$
在固定小实方形上时满足 (4) 的条件。$D_V b_{i,l}(F)$ 关于 $x,y$ 是总次数至多 $2l$ 的多项式，所要的 $D_V b_{i,l}(F_*)$ 是最高齐次部分在 $(1,\mathrm i)$ 的值。在逐行范数及平方平均范数中，这个取系数操作至多损失 $C^{2l}$，可先对任意范数一的线性泛函求值后作两次区间插值。结合 (6) 求和即证 (1)。配分本身的无零点性也由同一插值应用于对数的逐次系数得到，$2l$ 次系数在实方形上由全部倒根二次和乘 $(A d)^{2l-2}$ 控制。故对数级数在所用小盘内收敛，取指数即为原配分。

## 同轴场的小集合压缩

在 $H=f e_1$ 的情形，各轴互不混合。由[整段复盘 (2)](first.md#结论)，对任何复列 $u,v$，逐色有
$$
   |(u,\mathcal L v)_\mu|
       \lesssim_r (|u|,k |u|)_\mu^{1/2} (|v|,k |v|)_\mu^{1/2}.
$$
这只用实二次型上界，按右侧各自归一后极化，再拆实虚部。$k$ 是对称 Markov 核。若 $u$ 支在 $B$ 内，$k$ 在 $B$ 上的压缩按行和至多为 $C_p^{1/p}\mu(B)^a$，因此上述量至多为 $C\mu(B)^{a/2}\|u\|_2\|v\|_2$。令 $B=\{i:r_i(t)>\delta\}$，由上节的同轴整段界，
$$
     \mu(B)\lesssim_{N,r}D/(\lambda\delta^2).
$$
在补集上同时压缩两个指标，行和及列和至多为 $\delta$。取 $\delta=(D/\lambda)^{a/(2+2a)}$ 得 (2)。这里因同轴时纵、横各只有一种读数，直接逐色用 (6) 可使 (2) 的常数与 $N$ 无关。

在三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点的原温度周期态，以上结论可先取有限支撑的热力学极限。若 $f$ 为盒内主窗，沿[宽二荷纪录](../frame/rowmass.md#任意两枚标记与两个自由指标)，$\mu$ 与格胞体积可比，行幂条件对某个 $p>1$ 成立，故可用 (2)。这里把算子范数定在 $\mu$ 上，没有把结果加强到 Hilbert–Schmidt 范数，也未从 W 推出 $D=o(\lambda)$。
