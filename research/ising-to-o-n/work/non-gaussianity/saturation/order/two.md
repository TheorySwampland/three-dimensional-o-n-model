# 两段不同时间势的密度比较

**研究推导，待复核。** 取[同势公式](common.md)的假设，特别 $K_0=0$。给前两根轴分别施加任意光滑紧支非负势 $v,w$，其余轴零势。记删圈后的全部真实磁场律的任一聚点为 $\nu_{v,w}$，各轴依次记 $X,Y,Z_3,\ldots,Z_N$。参照律和一轴归一因子记作
$$
       \Gamma_{v,w}=\mathcal G_{B_v}\otimes\mathcal G_{B_w}
                                     \otimes\mathcal G_G^{\otimes(N-2)},
   \qquad Z_a=\mathbb E_{\mathcal G_G}e^{-Q(a)},\qquad
            Q(a)=\tfrac\alpha2\int a\,{:X^2:}.
$$
此处 Wick 定心总用 $G$。$e^{-Q(a)}d\mathcal G_G/Z_a=d\mathcal G_{B_a}$，见[有限剂量的换轴](../../scalar/orbit.md#换轴)。令 $s=(v+w)/2$。有**全部轴**的密度界
$$
       \boxed{\qquad
       c_-:=\frac{Z_v Z_w}{Z_{2s}}
          \ \le\ R=\frac{d\nu_{v,w}}{d\Gamma_{v,w}}\
          \le\ \frac{Z_v Z_w}{Z_s^2}=:c_+ .
              \qquad}                                               \tag{1}
$$
特别地，两轴单独的边缘连同全部未改动轴都恰为参考值。因此
$$
          \mathbb E_{\Gamma_{v,w}}[R\mid X,Z_3,\ldots,Z_N]
      =   \mathbb E_{\Gamma_{v,w}}[R\mid Y,Z_3,\ldots,Z_N]=1 .
$$
这里 $R$ 在将全部磁轴共同作任一固定正交旋转时不变。没有由这些投影单独断言 $R=1$。

## 历史的顺序

按[矩阵势删圈 (1)](../../unmarked/matrix.md#正核与给定配对)保留删去的全部圈。每一圈的定标时间读作 $a=L(v), b=L(w)$。忽略共同系数 $1/2$，三种势表 $(2s,0),(v,w),(s,s)$ 的删圈强度依次有
$$
        1-e^{-a-b}\le 2-e^{-a}-e^{-b}
                                      \le 2-2e^{-(a+b)/2}.
$$
三张历史的分母均为原图配分，给定历史后的半径也由同一份扣量决定。因而[同迹比较 (3)](../../unmarked/matrix.md#与同迹的单轴势比较)给出对任意非负测试的上下界。将 $(v,w)$ 改成另两表中的任意 $(a_1,a_2)$ 时，仍须保留自旋权的比，指数是
$$
             -Q_X(v-a_1)-Q_Y(w-a_2)
$$
的格点版本。这是无迹二次型，因 $a_1+a_2=v+w$。可先对该二次型的绝对值作光滑紧截断，在两侧用同一截断。由[两轴点分裂](../../scalar/orbit.md#扣除磁场的部分)，格距极限正是上式，故可单调放开。由[同势的全磁场 (2)](common.md#两根轴的所有磁矩)，另两表的全部轴均为参考律。变更高斯密度即得 (1)。单轴边缘结论由最后再删其余轴得到。

以任一固定正交变换同时转动全部颜色，给定历史后的配分不变，密度比只由无迹二次型给出。逐对取两轴平方差及非对角的点分裂，有限和后用同样的截断，便是[换轴公式 (4)](../../scalar/orbit.md#换轴)。与 $\Gamma_{v,w}$ 的密度比相消给 $R$ 的不变性。

用差 $d=(v-w)/2$ 可显式写上界。设 $H=\alpha B_s^{1/2}d B_s^{1/2}$，固定公共支撑上按势核算子理解。它是 Hilbert–Schmidt，且 $\|H\|<1$，因为 $|d|\le s$ 及
$\|\alpha B_s^{1/2}s B_s^{1/2}\|=\|\alpha\sqrt s G\sqrt s\|/(1+\|\alpha\sqrt s G\sqrt s\|)$。在 $\mathcal G_{B_s}$ 下对 $Q(d)$ 取正负两种指数，定心常数相消，按高斯二次型对角化有
$$
              c_+=\det(I-H^2)^{-1/2}.
$$
同样若 $H_s=\alpha B_s^{1/2}s B_s^{1/2}$，则
$c_-=c_+\det(I-H_s^2)^{1/2}$。由均值一和 (1)，
$$
             \|R-1\|_2\le D(v,w)
                    :=\sqrt{(c_+-1)(1-c_-)} .                     \tag{2}
$$
也可用一次绝对差上界 $2\min(c_+-1,1-c_-)$。

## 两桥占用和一枚切口

令 $\Delta_{ab;cd}$ 为两对磁窗的
$$
    \Pi_{ab;cd}\,[e^{-L_1(v)-L_2(w)}]-B_v(a,b)B_w(c,d).
$$
由实轴各给一对，删后物理读数就是这两条指定桥。再用两份边缘的等号，有
$$
  \Delta_{ab;cd}=
      \mathbb E_{\Gamma_{v,w}}
        (R-1)\big(X(a)X(b)-B_v(a,b)\big)
              \big(Y(c)Y(d)-B_w(c,d)\big).
$$
对任意两表磁窗 $g_i,h_j$ 分别在 $B_v,B_w$ 内积下正交归一，
$$
    \boxed{\qquad
        \sum_{i,j,k,l}|\Delta_{g_i g_j;h_k h_l}|^2
                                        \le4D(v,w)^2.
            \qquad}                                                 \tag{3}
$$
确实高斯坐标的二阶 Wick 乘积按无序下标取，重复下标时再除 $\sqrt2$，便是正交归一族。每一组改成有序求和各付二。这里的界与端窗数无关，并允许真正的带号窗。

再按一枚实际时间切口 $r$，首尾磁窗 $g,h$，位置窗 $\phi$。令 $L_-,L_+$ 为切口前后占用，写
$$
 \begin{aligned}
       J_{v,w}(\phi)&=
           \int d\mu_{gh}^0\int_0^T
               e^{-L_-(v)-L_+(w)}\phi(I_r)\,dr,\\
       J_{v,w}^{\rm ref}(\phi)&=\alpha\langle g,B_v\phi B_w h\rangle .
 \end{aligned}
$$
则
$$
 \boxed{\quad
    |J_{v,w}(\phi)-J_{v,w}^{\rm ref}(\phi)|
      \le 2\alpha D(v,w)\sqrt{B_v(g,g) B_w(h,h)}
             \left(\iint\phi(x)B_v(x,y)B_w(x,y)\phi(y)\,dx\,dy
             \right)^{1/2}.
            \quad}                                                  \tag{4}
$$
事实上[一枚切口](../../unmarked/split.md#切口与两条指定路径)用两个一维色块，给出 $J_{v,w}$ 为
$\alpha\int \phi(x)\mathbb E_{\nu_{v,w}}[X(g)X(x)Y(x)Y(h)]dx$
的点分裂极限。高斯侧有限二阶矩和极限均由 $B_v B_w\le G^2$ 的局部可积性给出。用 (3) 即得 (4)，因为在两份磁能量空间的张量积中，$\int\phi(x)\delta_x\otimes\delta_x\,dx$ 的范数平方就是最后的二次型，先用平滑近似单位定义。若核只按积分算子取值，可直接在固定紧区将 $\sqrt{|\phi|}B_v\sqrt{|\phi|}$ 等作 Hilbert–Schmidt 逼近。归一参考核的值在所有共同聚点相同，左侧则应在同一份聚点上读。

牛顿核时，$0\le B_v,B_w\le G$ 也是有号测试的算子顺序。对张量积用同一顺序，(4) 最后一项可由 $G^2$ 核的二次型上界。因其 Fourier 乘子为常数倍 $|\xi|^{-1}$，**切口位置密度之差**在 $\dot H^{1/2}$ 的范数至多为 $C\alpha D(v,w)\sqrt{B_v(g,g)B_w(h,h)}$。(1) 的点态界本身不能直接夹住 $J_{v,w}/J_{v,w}^{\rm ref}$，因为切口物理读数有符号。可用的是 (3)、(4)，或在[单桥之后](projection.md)直接对正的路径读数作比较。
