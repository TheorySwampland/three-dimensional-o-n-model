# 高斯磁窗与任意第二磁窗的混合累积量

**研究推导，待复核。** 任意有限铁磁球面图，固定有限 $N\ge2$，允许确定半径及任意实场，至少有一根共同的空轴。取该轴的两枚非负磁窗 $X,Y$，不要求支撑相交。设
$$
       \mathbb E X^2,\mathbb E Y^2\le1,\qquad
                  d=(-\operatorname{cum}_4 X)^{1/4}.
$$
由[实场锥定理](../../continuity/cone-source.md#实铁磁图)沿空轴的实根乘积，$d$ 有定义。以下给出
$$
 \boxed{\qquad
   \left|\frac{\operatorname{cum}(X^{[j]},Y^{[k]})}{j!k!}\right|
       \le C^{j+k}\begin{cases}
               d^{j-1}, & k=1,\\
               d^j, & k\ge2
          \end{cases}
      \qquad (j,k\ge1,\ j+k\ge3).
   \qquad}                                                        \tag{1}
$$
方括号表示同一变量重复的次数。若 $Y$ 有号，只须按逐点绝对值取窗后的二阶矩至多一，结论不变。$C$ 为数值常数。允许沿图列取联合极限。

## 两个正方向之间的矩阵

如[两枚磁读数](../skew/triple.md#两枚磁读数)使用 Helton–Vinnikov 定理。$\Phi(x,y)=\mathbb E e^{-\mathrm i(xX+yY)}$ 有实稳定多项式的紧一致逼近。每个足够靠后的逼近可写成
$$
                 a\det(H+x A+y B),\qquad
           H=H^{\mathsf T}\text{ 可逆},\quad
            A,B\succeq0,\quad A+B=I .
$$
具体地，对 $(x,y)=(s+t,s-t)$ 代入，纵向 $s$ 的虚部大于 $|\Im t|$ 即无零，故按引文得到 $H+sI+tD_0$ 的表示，$\|D_0\|\le1$，再换回即可。实背景不在所读轴上，故不破坏实系数或锥条件。

置
$$
          D=A^{1/2}H^{-1}A^{1/2},\quad
          E=B^{1/2}H^{-1}B^{1/2},\qquad
          C_0=B^{1/2}H^{-1}A^{1/2}.
$$
对数行列式在原点的系数给出
$$
  \|D\|_{\rm F}^2\to\mathbb E X^2,\quad
  \|E\|_{\rm F}^2\to\mathbb E Y^2,\quad
  \|C_0\|_{\rm F}^2\to\mathbb E XY,\quad
  \operatorname{tr}D^4\to d^4/6 .
$$
关键是
$$
                   \limsup\|C_0 C_0^{\mathsf T}\|_{\rm F}\le C d .   \tag{2}
$$
给 $X$ 加任意实场 $h$，即置 $x=\mathrm i h$。这时 $Y$ 的真实方差非负，考虑逼近中的对应数
$$
          -\partial_y^2\log\det(H+\mathrm i h A+yB)|_{y=0}
              =\operatorname{tr}E_h^2,\qquad
      E_h=E-\mathrm i h\,C_0(I+\mathrm i h D)^{-1}C_0^{\mathsf T}.
$$
真实配分在此为正，故任意固定 $h$ 可过极限。取 $h>0$ 使 $h d$ 充分小，则逼近序列上最终 $h\|D\|\le1/2$。令 $R=(I+h^2D^2)^{-1}$，则
$$
       \Re E_h=E-h^2 C_0 D R C_0^{\mathsf T},
               \qquad \Im E_h=-h C_0 R C_0^{\mathsf T}.
$$
$\|\Re E_h-E\|_{\rm F}\le\|\Im E_h\|_{\rm F}/2$，因为
$-\|D\| R\preceq D R\preceq\|D\|R$，且 $-Q\preceq P\preceq Q$ 蕴含 $\operatorname{tr}P^2\le\operatorname{tr}Q^2$，对 $Q\pm P$ 用迹乘积即可。又 $\Re\operatorname{tr}E_h^2=\|\Re E_h\|_{\rm F}^2-\|\Im E_h\|_{\rm F}^2$，其极限非负，故 $\limsup\|\Im E_h\|_{\rm F}\le2$。由 $R\succeq(4/5)I$ 可得 (2)，取 $h$ 为 $1/d$ 的充分小固定倍数。若 $d=0$，可取任意固定 $h$ 再送无穷。

## 读取各阶

对数行列式的混合系数是至多 $2^{j+k}$ 个迹词的线性组合，各系数绝对值至多一。若 $X,Y$ 在循环词中各分成 $l$ 段，迹词含 $j-l$ 个 $D$，$k-l$ 个 $E$，各 $l$ 个 $C_0$ 和 $C_0^{\mathsf T}$。这是将每个 $A,B$ 各拆成两个平方根再循环重排所得。$\limsup\|D\|\le d$、$\limsup\|E\|\le1$。对 $l\ge2$，用 Schatten Hölder 将全部过渡矩阵置于 $2l$ 范数，其余用算子范数，由 (2) 得
$$
              \limsup|\text{迹词}|
                    \le d^{j-l}\limsup\|C_0\|_{S_4}^{2l}
                    \le C^l d^j .
$$
若 $l=1,k\ge2$，两过渡矩阵各用四范数，另取一个 $E$ 用二范数，得上界 $C d^j$。若 $k=1$，两过渡矩阵各用二范数，得 $d^{j-1}$。送逼近极限即得 (1)。有号 $Y=Y_+-Y_-$ 时，先令第二窗为 $Y_++sY_-$，$0\le s\le1$，方差不超过绝对值窗的方差。再对次数至多 $k$ 的系数多项式从这个区间插值至 $s=-1$，只付 $C^k$，例如取等距的 $k+1$ 个节点用 Lagrange 公式。

## 余量独立与原子

设沿一列图，$(X,Y)$ 联合收敛，$X$ 的极限是方差 $\sigma^2>0$ 的中心高斯。允许把方差上界改为任一固定常数。由于非负磁窗次高斯，有号时可用两份非负窗和 Cauchy，收敛包含所有矩。由 (1)，在极限中
$$
           Y=a X+W,\qquad a=\mathbb E XY/\sigma^2,\qquad
                        W\ \text{与 } X\text{ 独立}.
$$
确实二阶混合累积量由投影消去，三阶以上的混合项全为零，矩母函数在零的邻域决定分布。

若 $Y$ 非负窗，且至少有两根共同空轴，进一步有
$$
                \Pr\{Y=X\}>0\quad\Longrightarrow\quad Y=X\ \text{几乎必然}.
                                                                    \tag{3}
$$
若 $a\ne1$，$Y-X$ 包含独立的非退化高斯项，不可能在零有原子。若 $a=1$，余量 $W$ 的特征函数是 $Y$ 的特征函数除以无零的高斯因子，所以零点全实。又 $W$ 的特征函数阶至多二，且 $W$ 是旋转不变的至少二维随机向量的单坐标，沿子列带入其余空轴即可。由[横轴原子论证](pin.md#正的弱磁窗)，原点有原子时必须恒零。这证明了 (3)。
