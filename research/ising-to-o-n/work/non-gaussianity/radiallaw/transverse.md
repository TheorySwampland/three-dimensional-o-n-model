# 镜面预测的横向余项只剩一个二阶常数

**研究推导，待复核。** 采用[镜面预测](align.md)和[缩窗高矩](patch.md)的三维最近邻、固定有限 $N\ge3$、W、二进可积牛顿纪录 $r\ll s$，$s g_s/(r g_r)\to1$。这里去掉 $\tau/\theta$ 的下界，允许它趋零。记 $d=1/2$、$\alpha=1/\sqrt2$、$b=a/2>0$，其中 $a$ 来自[收缩式 (1)](contract.md#结论)。以 $M,D$ 兼记联合极限，
$$
   M_s=\frac{\mathbb E[\mathbf S_p\mid\mathcal F]}{\sqrt\theta},
                   \quad
   D_s=\frac{\mathbb E[\operatorname{tf}
                      (\mathbf S_p\mathbf S_p^{\mathsf T})\mid\mathcal F]}
                    {\tau},\qquad (M_s,D_s)\Longrightarrow(M,D).
$$
每轴 $M_j$ 为方差 $d$ 的独立中心高斯。$p=p_r$ 是归一化磁窗，$p'$ 为其镜像。各次固定矩均收敛。

## 结论

有 $\delta\ge0$ 及同一联合律内的实向量 $V$，使
$$
 \boxed{\begin{aligned}
      D &= \operatorname{tf}(bMM^{\mathsf T}
                             +MV^{\mathsf T}+VM^{\mathsf T}),\\
       \mathbb E[V\mid M]&=0,\qquad
       \mathbb E[VV^{\mathsf T}\mid M]=\delta I .
 \end{aligned}}                                                     \tag{1}
$$
因此
$$
  \boxed{\qquad
        \frac{\langle z_p^2\bar z_{p'}^2\rangle}{\tau^2}
                        \longrightarrow 2b^2 d^2+4d\,\delta .
         \qquad}                                                    \tag{2}
$$
这里未证明 $\delta=0$ 或 $b=1$。在 $\tau/\theta$ 趋于正数时这两点由[强收敛](align.md#结论)已知。$V$ 可取为 $D,M$ 几乎处处唯一确定的可测函数，未断言其为独立高斯。

## 横向取等

在[条件矩阵方向](align.md#条件矩阵的方向)中，直至 $\operatorname{tr}_{e^\perp}R\to0$ 依概率成立，不用 $\tau/\theta$ 的下界。直接引用时改用[缩窗高矩 (2)](patch.md#结论)控制误差。特别地
$$
          \mathbb E[D\mid M]=b\operatorname{tf}(MM^{\mathsf T}) .
$$
又因 $R$ 在 $e^\perp$ 上半负定，极限的 $D$ 在 $M^\perp$ 上的限制是单位阵的倍数。对非零向量 $x$，满足此限制的实对称无迹矩阵全都唯一表示为
$$
           v\longmapsto \operatorname{tf}(xv^{\mathsf T}+vx^{\mathsf T}).
$$
取 $e=x/|x|$，交叉元给 $|x|\operatorname{pr}_{e^\perp}v$，纵向元给 $2(1-1/N)x\cdot v$，即可验明。对 $D-b\operatorname{tf}(MM^{\mathsf T})$ 用此逆映射定义 $V$。其模至多 $C(|D|+|M|^2)/|M|$。因 $N\ge3$，高斯逆模有略高于二的矩，故 $V$ 二阶可积，且 $\mathbb E[V\mid M]=0$。

## 两侧胶合的有限磁阶

记 $D(u)=u^{\mathsf T}D u$，内积不用复共轭。对任意复向量 $u,v$，
$$
        \mathbb E[D(u)D(v)\mid M]
                   \quad\text{是 $M$ 的总次数至多四的多项式。}       \tag{3}
$$
先用共纵轴的零向量
$$
   u=(e_1+\mathrm i a)/\sqrt2,\qquad
   v=(e_1+\mathrm i c)/\sqrt2,\qquad
            a,c\perp e_1,\qquad |a|=|c|=1 .
$$
本页 $e_1$ 除几何镜面以外指第一根颜色轴。在任一固定非负平面磁窗 $\mathbf F_j$ 上，胶合给
$$
 \mathbb E[D_s(u)D_s(v)e^{h\cdot\mathbf F_j}]
   =\tau^{-2}
       \left\langle(u\cdot\mathbf S_p)^2
                   (v\cdot\mathbf S_{p'})^2 e^{h\cdot\mathbf F_j}\right\rangle .
                                                                    \tag{4}
$$
非负窗取[整面磁预测](align.md#整面磁预测)的 Poisson 截断。当 $h$ 在复紧集时，左侧由[预测高矩](patch.md)及平面窗的普通磁指数一致有界。

取 $h=t(\xi e_1+\mathrm i w)$，$\xi>|w|,\ w\perp e_1$ 实。由[共纵轴实稳定性](../insert/phase.md#同一纵轴和多种横向零向量)及[逐标签有限磁阶](../tensor/flag.md#按固定标签逐次加一条腿)，(4) 的极限除以相应磁高斯指数后为 $t$ 的次数至多四的多项式。逐标签比值论证中每根标签可各乘 $1/\sqrt\tau$，只需要末项在 $t=1$ 有界，正性由实配对给出。对 $(\xi,w)$ 作多项式延拓即有任意 $h$ 的总次数界。

再送 $j$ 到无穷。高斯极限中的平面窗趋于 $M$，指数由高斯矩控制，故
$$
          \mathbb E[D(u)D(v)e^{h\cdot M-d h\cdot h/2}]
                               \quad\text{次数至多四。}
$$
Hermite 展开证得 (3)。上述 $uu^{\mathsf T}$ 的实、虚部张成全部无迹对称矩阵，因改变 $a$ 及其符号可分别读 $D_{11}-D_{aa}$ 和 $D_{1a}$。对 $v$ 同理，遂有一般情形。

## 条件方差的三个参数

写 $Y=D-b\operatorname{tf}(MM^{\mathsf T})$。由 (3)，$\mathbb E[Y\otimes Y\mid M=x]$ 可取全空间上的偶多项式 $P(x)$，次数至多四，半正定且在正交变换下协变。这些恒等式与闭不等式由高斯全支撑延至各点。对 $x\ne0$，$P(x)$ 支撑在上面逆映射的像。特别 $P(0)=0$，因为可沿每根坐标轴趋于零，像的交仅有零。确实任一非对角元都能用垂直于对应两轴的第三轴消掉，任意两对角元也被迫相等。

在 $x=t e_1$，由 $e_1^\perp$ 上的旋转不变性，$\mathbb E[VV^{\mathsf T}\mid M=x]$ 具有纵向值 $L(t)$ 和横向值 $T(t)$。下式均取 $P(t e_1)$ 所给的连续版本，
$$
        t^2 T(t)=\mathbb E[Y_{12}^2\mid M=t e_1],\qquad
        4t^2 L(t)=\mathbb E[(Y_{11}-Y_{22})^2\mid M=t e_1] .
$$
故两者为常数加 $t^2$ 倍常数。两常数项必须相同。确实取 $u=(e_1+\mathrm i e_2)/\sqrt2$，则
$$
   \mathbb E[(u^{\mathsf T}Yu)^2\mid M=x]
       =4\big(L(|x|)-T(|x|)\big)\frac{(u\cdot x)^4}{|x|^2}.
$$
左侧为多项式，$|x|^2$ 不整除 $(u\cdot x)^4$，故 $L(0)=T(0)$。得到
$$
        \mathbb E[VV^{\mathsf T}\mid M=x]=
                (\delta+u_1|x|^2) I+u_2 xx^{\mathsf T},
                  \quad \delta,\ u_1,\ u_1+u_2\ge0 .               \tag{5}
$$

## 纵向虚源的最高项

再用 $u=(e_1+\mathrm i e_2)/\sqrt2$，$v=\bar u$。令 $A_1=u\cdot M,\ A_2=D(u)$，$B_1=v\cdot M,\ B_2=D(v)$。记实系数多项式
$$
        P_{ik}(t)=\mathbb E[A_i B_k\,e^{t M_1-dt^2/2}]
                              \qquad (i,k\in\{1,2\}).
$$
有限格点上先以 $z_p,\bar z_{p'}$ 各一枚为背景，各另给一枚同方向的可选标号。以第一轴磁窗 $\mathbf F_j^1$ 取 $\mathrm i t$ 的源，按[两项可选标号 (4)](second.md#分离位置上的约定)有常数项乘二标号项减去两份单标号项的积非负。背景用 $1/\sqrt\theta$，追加标号用 $\sqrt\theta/\tau$，左右两边使用同一规范。按 (4) 同样胶合，再先格距后 $j$ 取限，除去共同的正高斯因子，得
$$
          P_{11}(\mathrm i t)P_{22}(\mathrm i t)
              -P_{12}(\mathrm i t)P_{21}(\mathrm i t)\ge0
                                       \qquad(t\in\mathbb R).
                                                                    \tag{6}
$$
两份单标号项在纯虚轴为纯虚数，故此处是代数积。

按高斯平移，$P_{ik}(t)$ 的最高 $i+k$ 次系数可直接将条件期望的齐次最高项取在 $d e_1$。前两式用 $\mathbb E[V\mid M]=0$，末式还用 (5)，得到
$$
 \begin{aligned}
 [t^2]P_{11}&=d^2/2,\\
 [t^3]P_{12}=[t^3]P_{21}&=b d^3/(2\sqrt2),\\
 [t^4]P_{22}&=d^4\big(b^2/4+2u_1+u_2\big).
 \end{aligned}
$$
例如余项给 $4(u\cdot x)(v\cdot x)[u_1|x|^2(u\cdot v)+u_2(u\cdot x)(v\cdot x)]$。在 (6) 取 $t^6$ 的系数，得 $2u_1+u_2\le0$。由 (5) 的两个非负条件，必有 $u_1=u_2=0$。这就证明 (1)。最后以 $P_{22}(0)$ 读反射平方，$\mathbb E|u\cdot M|^4=2d^2$，故得 (2)。

在 (6) 中，$\delta$ 不受上界。事实上它对 $P_{22}(\mathrm i t)$ 的贡献是 $4\delta P_{11}(\mathrm i t)$，对整个左端的贡献是 $4\delta P_{11}(\mathrm i t)^2\ge0$。仅检验这两个可选标号的所有纵向场值，无法删去 (2) 中的第二项。
