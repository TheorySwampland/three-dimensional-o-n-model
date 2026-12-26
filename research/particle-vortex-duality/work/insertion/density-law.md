# 有旋净流的全频特征函数与整密度

**条件定理，研究推导待复核。** 取全格自由真空净流极限 $X$，假定三维零场 XY 在 $\beta_\chi$ 的标准柱曲率一致有界，同列 $\beta_\chi/2\le b_R\le\beta_\chi$，$R m_{\rm ax}(b_R)\le M$。含临界温度，不要求正质量隙。任取实光滑紧支向量窗 $F$，$\operatorname{curl}F\ne0$，记
$$
           Z_L=X(F(\cdot/L)),\qquad M_L(z)=\mathbb E e^{z Z_L} .
$$
有 $c_F>0$，使
$$
      \boxed{\qquad
         0<M_L(\mathrm i u)\le
              \exp\big\{-c_F\min(Lu^2,(L|u|)^{3/2})\big\},
                      \qquad u\in\mathbb R,\quad L\ge1 .
               \qquad}                                               \tag{1}
$$
若 $F$ 在光滑紧支拓扑下遍历不含梯度的紧集，可用同一个正常数。故任意有限组模梯度线性无关的这类窗，联合连续净流律有延拓至全部复空间的密度。这里的密度是实欧氏净流概率的密度。

## 在一枚小盒检测实角损失

取开立方体 $Q$，在其闭包上 $\operatorname{curl}F$ 的某分量有固定的严格符号和正下界。取物理中心 $x_0\in L Q$，物理半宽 $d\le d_0\le1$，$d_0$ 稍后取小。令 $H$ 为该立方体的自由格点子图。取格点中心即可。将 $F(\cdot/L)$ 减去常向量 $F(x_0/L)$，在格距倒数 $dR$ 的坐标中写
$$
          B(y)=\frac Ld\big(F(x_0/L+d y/L)-F(x_0/L)\big).
$$
乘一张在半径一立方体上恒一、支在稍大盒内的固定光滑切口。所得族在光滑拓扑下相对紧，允许 $d/L=0$ 时取一次微分。闭包中每窗都在中央小盒有同一旋度分量的严格符号，因为该处分量就是原旋度的平移缩放。必要时先把 $Q$ 缩小，再取 $d_0$ 小。在 $H$ 上净流消去常值表，所以
$$
                X_R(F(\cdot/L))=\frac{d^2}{L} X_{dR}(B).
$$
有常数 $c,C>0$，使 $dR$ 充分大时
$$
      \mathbb E_H X_{dR}(B)^2\ge c,\qquad
      \mathbb E_H X_{dR}(B)^4\le C .                                 \tag{2}
$$
上界由[任意自由子图的局部指数矩](torus.md#一个二阶输入)。下界使用[有旋窗的三次增压证明](cubic.md#在一批邻近的方周上读环量)。说明其在当前子图的适用性。取固定小方周及相邻一族方周都在中央小盒内部，环量有统一正下界。按该文在这些周上放入半宽 $\lceil A dR/s\rceil$ 的自由方环管，先取 $A$ 充分大，再固定 $s$ 充分大。所有管连同余测试都可放在 $H$ 内，因为 $dR\,m_{\rm ax}(b_R)\le M$，所需 $A,s$ 与 $d,L,R$ 无关。用带荷反射帽下界、余窗估计和并图补边，补边只补到 $H$，仍给 $\log\mathbb E_H e^{s X_{dR}(B)}\ge c' s^3$。固定 $s$ 后用 Cauchy 和同剂量两倍的上界，得 $X_{dR}(B)$ 以统一正概率超过一个正数，从而得 (2)。

有限自由图任意实角的配分比都严格正。由 (2) 及 $\cos v\le1-v^2/2+v^4/24$，
$$
            \mathbb E_H e^{\mathrm i t X_{dR}(B)}
                    \le e^{-c_1 t^2}\quad(|t|\le t_0)
$$
对固定 $t_0>0$ 成立。这一步只在小盒上使用小剂量。

## 把任意频率放到适当小的盒

对 $u\ne0$ 取
$$
                   d=d_0\min(1,\sqrt{L/|u|}),
                       \qquad d_0^2\le t_0 .
$$
则每盒的实角剂量 $u d^2/L$ 至多为 $t_0$。在 $LQ$ 中可放 $c_Q(L/d)^3$ 枚互不相交的小立方体，$d_0$ 可按 $Q$ 缩小，先固定 $u,L$ 再送格距。用[实角增边](../../../ising-to-o-n/work/lee/phase/rayleigh.md)从这些独立小盒的并图补回全格，配分比只会减小，故
$$
           \log M_L(\mathrm i u)
                  \le -c_2(L/d)^3 (u d^2/L)^2=-c_2 L u^2 d .
$$
这就是 (1) 的上界。下界由[相位二次比较 (1)](../../../ising-to-o-n/work/walsh/finite/opposite.md#任意相位)，$M_L(\mathrm i u)\ge e^{-u^2\operatorname{Var} Z_L/2}$。对于原格，只要 $dR$ 充分大，同一上界成立，所以可一直使用至 $|u|\le c L R^2$。对紧测试族用严格旋度小盒的有限邻域覆盖即可。

同一 $L$ 下若 $F_1,\ldots,F_k$ 模梯度线性无关，$F=\sum v_iF_i,\ |v|=1$ 满足紧族条件。故联合特征函数在无穷远至多 $e^{-c_L |p|^{3/2}}$。Fourier 逆变换在每个复紧集绝对收敛而且可逐次微分，给出所称整密度。

## 高实频上的固定虚移

若 $R m_{\rm ax}(b_R)$ 另有正下界，则对充分小的固定 $s_1>0$，有
$$
       \left|\frac{M_L(s+\mathrm i u)}{M_L(s)}\right|
        \le\exp\big\{ C s^2 L-c\min(Lu^2,(L|u|)^{3/2})\big\},
                     \qquad |s|\le s_1 .                             \tag{3}
$$
确实，按[虚偏移平方比较 (1)](../shell/gram.md#虚偏移的平方比较)，有限图上
$$
            |M_L(s+\mathrm i u)|
                    \le M_L(\mathrm i u)
                                  \frac{\sqrt{M_L(2s)}}{M_L(s)} .
$$
固定 $s,u,L$ 传格距极限，再由[小实剂量线性上界](linear.md)即得 (3)。因此 $u$ 离零超过任意固定正数以后，只须把 $s_1$ 取足够小，就有与 (1) 同型的高频界，常数可减半。
